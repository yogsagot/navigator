"""The plugin in Navigator: nothing sent unasked, a file explained after a Yes, a command put on the
command line and not run, and the git plugin's Commit window given *Suggest message*."""

from __future__ import annotations

import asyncio
from types import SimpleNamespace

from conftest import PACKAGE, command_json

from navkit.events import KeyEvent

from navigator.testing import IDLE, LISTED, Sandbox, Until, plugin_app, run_app


def _run(command):
    def act(a):
        from navkit import commands

        a.shell.spawn(commands.run(a, command()))
    return act


def _on(name):
    def act(a):
        panel = a.shell.active_manager.active_panel
        panel.cursor = [entry.name for entry in panel.items].index(name)
    return act


def _prompt(a):
    return getattr(a.modal, "prompt", "") or ""


def test_nothing_is_sent_at_start_on_listing_or_on_f3(fake, tmp_path):
    files = tmp_path / "files"
    files.mkdir()
    (files / "notes.txt").write_text("hello\n")
    with Sandbox(tmp_path / "sandbox"):
        app = plugin_app(PACKAGE, directory=files)
        run_app(app, [Until(lambda a: a.plugins.get("assistant").state == "started"), LISTED, _on("notes.txt"),
                      KeyEvent("f3"), IDLE])
    assert fake.sent == []


def test_explain_asks_first_then_opens_the_answer_in_the_viewer(fake, tmp_path):
    from navigator.widgets.viewer.file_window import FileWindow

    from navigator_plugin_assistant.commands import ExplainFile

    files = tmp_path / "files"
    files.mkdir()
    (files / "setup.cfg").write_text("[metadata]\nname = demo\n")
    fake.reply = "# setup.cfg\n\nA package's metadata."
    seen: dict = {}
    with Sandbox(tmp_path / "sandbox"):
        app = plugin_app(PACKAGE, directory=files)

        def viewing(a):
            window = a.shell.desktop.active_window
            return isinstance(window, FileWindow) and str(window.viewer.path).endswith("setup.cfg.explanation.md")

        run_app(app, [Until(lambda a: a.plugins.get("assistant").state == "started"), LISTED, _on("setup.cfg"),
                      _run(ExplainFile), Until(lambda a: "Go on?" in _prompt(a)),
                      lambda a: seen.update(asked=_prompt(a), sent_before=len(fake.sent)),
                      KeyEvent("enter"), IDLE, Until(viewing),
                      lambda a: seen.update(path=a.shell.desktop.active_window.viewer.path)])
    assert "setup.cfg" in seen["asked"] and "claude-opus-5-5" in seen["asked"]
    assert seen["sent_before"] == 0 and len(fake.sent) == 1
    assert "name = demo" in fake.sent[0]["messages"][0]["content"]
    assert open(seen["path"]).read() == fake.reply


def test_a_binary_file_is_refused_and_a_big_one_asked_about(fake, tmp_path):
    from navigator_plugin_assistant.commands import ExplainFile

    files = tmp_path / "files"
    files.mkdir()
    (files / "a.bin").write_bytes(b"\x7fELF\0\0\0")
    (files / "big.txt").write_text("x" * (300 * 1024))
    seen: dict = {}
    with Sandbox(tmp_path / "sandbox"):
        app = plugin_app(PACKAGE, directory=files)
        run_app(app, [Until(lambda a: a.plugins.get("assistant").state == "started"), LISTED,
                      _on("a.bin"), _run(ExplainFile), Until(lambda a: "not a text file" in _prompt(a)),
                      KeyEvent("enter"),
                      _on("big.txt"), _run(ExplainFile), Until(lambda a: "KiB" in _prompt(a)),
                      lambda a: seen.update(asked=_prompt(a)), KeyEvent("escape"), IDLE])
    assert "first 256 KiB" in seen["asked"]
    assert fake.sent == []


def test_a_command_is_put_on_the_command_line_and_not_run(fake, tmp_path):
    from navigator_plugin_assistant import actions
    from navigator_plugin_assistant.commands import CommandFromDescription

    actions.Session.allowed = True  # asked already this session
    fake.reply = command_json("find . -name '*.log' -mtime +7", "Lists log files older than a week.")
    seen: dict = {}
    with Sandbox(tmp_path / "sandbox"):
        app = plugin_app(PACKAGE, directory=tmp_path)

        def describe(a):
            a.modal.line.value = "old log files"

        run_app(app, [Until(lambda a: a.plugins.get("assistant").state == "started"), LISTED,
                      _run(CommandFromDescription), Until(lambda a: a.modal is not None), describe,
                      KeyEvent("enter"), IDLE,
                      Until(lambda a: a.shell.command_line.value.startswith("find")),
                      lambda a: seen.update(line=a.shell.command_line.value)])
    assert seen["line"] == "find . -name '*.log' -mtime +7"
    content = fake.sent[0]["messages"][0]["content"]
    assert "old log files" in content and "Current directory:" in content
    assert fake.sent[0]["output_config"]["format"]["type"] == "json_schema"


def test_the_commit_window_gets_suggest_message_from_the_staged_diff(fake, tmp_path):
    from navigator_plugin_git import api

    from navigator_plugin_assistant import actions

    actions.Session.allowed = True
    fake.reply = "Change the greeting\n\nSay hello to everyone."
    result: dict = {}
    with Sandbox(tmp_path / "sandbox"):
        app = plugin_app(PACKAGE, directory=tmp_path)

        def suggest(a):
            sources = [s for s in api.MESSAGE_SOURCES.values() if s.owner == "assistant"]
            result["sources"] = len(sources)
            window = SimpleNamespace(application=a, repo=SimpleNamespace(
                staged_diff=lambda limit=0: ("diff --git a/hello b/hello\n+hello everyone\n", False)))

            async def go():
                result["text"] = await sources[0].suggest(window)

            a.shell.spawn(go())

        run_app(app, [Until(lambda a: a.plugins.get("assistant").state == "started"), suggest, IDLE,
                      Until(lambda a: "text" in result)])
    assert result["sources"] == 1
    assert result["text"] == "Change the greeting\n\nSay hello to everyone."
    assert "+hello everyone" in fake.sent[0]["messages"][0]["content"]
    assert not [s for s in api.MESSAGE_SOURCES.values() if s.owner == "assistant"]  # taken back at stop
