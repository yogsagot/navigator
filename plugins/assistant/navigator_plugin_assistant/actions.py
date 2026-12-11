"""What the commands do: the file (or question, or diff) gathered on a
thread, the user asked before anything is sent, the request made on a thread
under a box with Cancel, the answer shown.

Nothing is sent but by these commands, and each says what it sends: the
first request of a session asks first (``[plugin_assistant] confirm``), and
a file bigger than ``max_file_kib`` is asked about before its first part is
sent.  A suggested command is put on the command line, never run.
"""

from __future__ import annotations

import asyncio
import os
import platform
import re
from pathlib import Path
from typing import Any

from navkit.i18n import tr
from navml.widgets.dialog.control import escape_caption
from navml.widgets.dialog.dialog import Dialog

from navigator_plugin_assistant import client, keys, prompts
from navigator_plugin_assistant.settings import settings

#: How much of a file's start is looked at to tell it is not text.
SNIFF = 8192


class Session:
    """What one Navigator session has said: whether sending was allowed yet."""

    allowed = False


def _box(app: Any, text: str, title: str = "") -> None:
    app.shell.spawn(Dialog(title=title or tr("Assistant"), prompt=escape_caption(text), buttons="ok").execute(app))


async def _allowed(app: Any, what: str) -> bool:
    """The session's first request asks; later ones go (unless ``confirm`` is off from the start)."""
    if Session.allowed or not settings().confirm:
        return True
    prompt = tr("{what} will be sent to Anthropic's {model}. Go on?").format(what=what, model=settings().model)
    if await Dialog(title=tr("Assistant"), prompt=escape_caption(prompt), buttons="yes-no").execute(app) is not True:
        return False
    Session.allowed = True
    return True


async def _ask(app: Any, work: Any, caption: str) -> Any:
    """*work* (a blocking request) on a thread, a box with Cancel while it takes; None when cancelled
    or failed (said in a box)."""
    from navigator.lib.system.progress import run_with_progress
    from navigator.widgets.editor.loading import FileJob, progress_box

    job = FileJob()
    job.position = job.total = 0
    try:
        result = await run_with_progress(app, work, job, lambda: progress_box(job, caption))
    except client.AssistantError as error:
        _box(app, str(error))
        return None
    if job.stopped:
        return None  # cancelled: the answer, when it comes, is not wanted
    return result


def _options() -> dict[str, Any]:
    shown = settings()
    return {"model": shown.model, "effort": shown.effort, "key": keys.api_key()}


# -- explaining a file ---------------------------------------------------------------------------


def _selected_file(app: Any) -> Any:
    manager = getattr(app.shell, "active_manager", None)
    panel = getattr(manager, "active_panel", None)
    entry = getattr(panel, "selected", None)
    if entry is None or entry.is_dir or entry.name == "..":
        return None, None
    return panel.entry_location(entry), entry


def _read(location: Any, limit: int) -> tuple[bytes, bool]:
    """On a thread: up to *limit* bytes of the file, and whether there was more."""
    from navigator.lib.drives import drive_of

    with drive_of(location).open_read(location) as stream:
        data = stream.read(limit + 1)
    return data[:limit], len(data) > limit


async def explain_file(app: Any, *, summarise: bool) -> None:
    """*Explain this file* / *Summarise this file*: the answer opened in the viewer as Markdown."""
    location, entry = _selected_file(app)
    if location is None:
        return
    limit = max(settings().max_file_kib, 1) * 1024
    try:
        data, more = await asyncio.to_thread(_read, location, limit)
    except OSError as error:
        _box(app, f"{entry.name}: {error.strerror or error}")
        return
    if b"\0" in data[:SNIFF]:
        _box(app, tr("{name} is not a text file").format(name=entry.name))
        return
    if more:
        prompt = tr("{name} is bigger than {limit} KiB. Send only its first {limit} KiB?").format(
            name=entry.name, limit=limit // 1024)
        if await Dialog(title=tr("Assistant"), prompt=escape_caption(prompt), buttons="yes-no").execute(app) is not True:
            return
    elif not await _allowed(app, tr("{name} ({size} bytes)").format(name=entry.name, size=len(data))):
        return
    Session.allowed = True
    text = data.decode("utf-8", errors="replace")
    note = tr("Only the first {limit} KiB of the file are sent.").format(limit=limit // 1024) if more else ""
    message = f"File name: {entry.name}\n{note}\n\n<file>\n{text}\n</file>"
    system = prompts.SUMMARISE if summarise else prompts.EXPLAIN
    answer = await _ask(app, lambda: client.ask(system, message, **_options()),
                        tr("Summarising {name}") if summarise else tr("Explaining {name}"))
    if answer is None:
        return
    await show_answer(app, entry.name, "summary" if summarise else "explanation", answer)


async def show_answer(app: Any, name: str, kind: str, answer: client.Answer) -> None:
    """*answer* written as Markdown in the plugin's cache and opened in the viewer, rendered."""
    from navigator.lib.config.file_history import open_viewer

    from navigator_plugin_assistant import PLUGIN

    safe = re.sub(r"[^\w.-]+", "_", name)[:80] or "file"
    if PLUGIN is not None:
        cache = PLUGIN.cache_dir
    else:  # the plugin's cache as Plugin.cache_dir names it -- never the working directory
        from navigator.settings import cache_dir

        cache = cache_dir() / "plugin-cache" / "assistant"
    path = cache / "answers" / f"{safe}.{kind}.md"
    text = answer.text
    if answer.cut:
        text += "\n\n" + tr("*The answer was cut short.*")

    def write() -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, "utf-8")

    await asyncio.to_thread(write)
    await open_viewer(app.shell.desktop, path)


# -- a command from a description ----------------------------------------------------------------


async def command_from_description(app: Any) -> None:
    """*Command from description*: the command put on the command line, what it does in a toast."""
    from navigator.widgets.shell.edit_line_dialog import EditLineDialog

    description = await EditLineDialog("", history="plugin_assistant_ask", title=tr("Command from description"),
                                       caption=tr("~W~hat should the command do?")).execute(app)
    if not description or not description.strip():
        return
    if not await _allowed(app, tr("What you typed, the directory's path and the name of your shell")):
        return
    manager = getattr(app.shell, "active_manager", None)
    panel = getattr(manager, "active_panel", None)
    where = str(panel.path) if panel is not None and panel.location.is_local else str(Path.cwd())
    context = (f"Operating system: {platform.system()} {platform.release()}\n"
               f"Shell: {os.environ.get('SHELL', '/bin/sh')}\nCurrent directory: {where}\n\nTask: {description.strip()}")
    found = await _ask(app, lambda: client.ask_json(prompts.COMMAND, context, prompts.COMMAND_SCHEMA, **_options()),
                       tr("Asking for a command"))
    if not found:
        return
    command = str(found.get("command", "")).strip()
    if not command or "\n" in command.strip():
        _box(app, tr("No single command came back:") + "\n" + command)
        return
    app.shell.command_line.set_text(command)
    explanation = str(found.get("explanation", "")).strip()
    if explanation:
        app.shell.toast(explanation, title=tr("Not run: read it, then press Enter"))


# -- a commit message, for the git plugin's Commit window -----------------------------------------


async def suggest_commit_message(window: Any) -> str | None:
    """The git plugin's message source: what is staged, described as a commit message."""
    app = window.application
    if window.repo is None or app is None:
        return None
    limit = max(settings().max_file_kib, 1) * 1024
    try:
        diff, cut = await asyncio.to_thread(window.repo.staged_diff, limit)
    except Exception as error:  # the git plugin's GitError, which this plugin does not import
        _box(app, str(error))
        return None
    if not diff.strip():
        _box(app, tr("Nothing is staged"))
        return None
    if cut:
        prompt = tr("The staged changes are bigger than {limit} KiB. Send only their first {limit} KiB?").format(
            limit=limit // 1024)
        if await Dialog(title=tr("Assistant"), prompt=escape_caption(prompt), buttons="yes-no").execute(app) is not True:
            return None
    elif not await _allowed(app, tr("The staged changes ({size} bytes)").format(size=len(diff.encode()))):
        return None
    Session.allowed = True
    message = ("The diff was cut short.\n\n" if cut else "") + f"<diff>\n{diff}\n</diff>"
    answer = await _ask(app, lambda: client.ask(prompts.COMMIT, message, **_options()), tr("Writing a commit message"))
    if answer is None:
        return None
    return answer.text.strip().strip("`").strip() or None
