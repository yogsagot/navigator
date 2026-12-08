"""PDF tools for Navigator: merge, split, extract and rotate pages, encrypt
and decrypt -- on the files the panel has selected.

A plugin (``plugin.toml``'s entry is :class:`PdfToolsPlugin`) on pypdf,
which Navigator already has for its viewer.  Each operation (:mod:`.pdfops`)
runs on a thread under a progress box (``Manager.watch_job``), asks the
``file.write`` hook about every file it will write before it writes one
(``hooks.asker``), writes each whole or not at all, and never overwrites a
file but the one *Rotate pages* was told to replace.
"""

from __future__ import annotations

import asyncio
from collections.abc import Callable
from pathlib import Path
from typing import Any

from navkit.i18n import tr, tr_n
from navml.widgets.dialog.control import escape_caption
from navml.widgets.dialog.dialog import Dialog

from navigator.plugin import Plugin

from navigator_plugin_pdftools import pdfops
from navigator_plugin_pdftools.commands import DecryptPdf, EncryptPdf, ExtractPages, MergePdfs, RotatePages, SplitPdf

#: The origin the ``file.write`` hook is told.
ORIGIN = "plugin_pdftools"
#: The commands that work on one PDF at a time (the one at the cursor, or each selected).
SINGLE = (SplitPdf, ExtractPages, RotatePages, EncryptPdf, DecryptPdf)


def _pdfs(app: Any) -> tuple[Any, Any, list[Path]]:
    manager = getattr(app.shell, "active_manager", None)
    panel = getattr(manager, "active_panel", None)
    if panel is None or not panel.location.is_local:
        return manager, panel, []
    found = []
    for entry in manager.selection(panel):
        if not entry.is_dir and entry.name.lower().endswith(".pdf"):
            found.append(Path(getattr(entry, "directory", None) or panel.location.local) / entry.name)
    return manager, panel, found


def refusal(app: Any, command: Any) -> str:
    _manager, panel, pdfs = _pdfs(app)
    if panel is None or not panel.location.is_local:
        return tr("PDF files are worked on on this computer's disk only")
    if isinstance(command, MergePdfs) and len(pdfs) < 2:
        return tr("Select two PDF files or more")
    if not pdfs:
        return tr("No PDF file is selected")
    return ""


def enables(app: Any, command: Any) -> bool:
    return not refusal(app, command)


async def _say(app: Any, text: str) -> None:
    await Dialog(title=tr("PDF tools"), prompt=escape_caption(text), buttons="ok").execute(app)


async def run(app: Any, manager: Any, title: str, work: Callable[[pdfops.PdfJob, Any], Any]) -> list[Path]:
    """*work(job, ask)* on a thread under a progress box; told to ``file.write`` after; failures said."""
    from navigator.lib.plugins import hooks
    from navigator.lib.system.job import Stopped
    from navigator.widgets.manager.find_progress import FindProgress

    job = pdfops.PdfJob()
    ask = hooks.asker(job, ORIGIN)
    running = asyncio.ensure_future(asyncio.to_thread(work, job, ask))

    def make_box() -> Any:
        box = FindProgress()
        box.title = title
        box.count_row.visible = False
        return box

    def refresh(box: Any) -> None:
        box.directory = f"{job.count}/{job.total}  {job.current}"

    problem = ""
    try:
        await manager.watch_job(running, job, make_box, refresh, title=title)
        await running
    except hooks.WriteRefused as refused:
        problem = str(refused)
    except pdfops.PdfError as error:
        problem = str(error)
    except Stopped:
        pass
    except OSError as error:
        problem = f"{error.filename or ''}: {error.strerror or error}".lstrip(": ")
    finally:
        if not running.done():
            job.stop()
    if job.written:
        hooks.told_writes(list(job.written), ORIGIN)
    for each in (manager.active_panel, manager.passive_panel):
        each.reload()
    if problem:
        await _say(app, problem)
    elif job.written and len(job.written) > 1:
        toast = getattr(app.shell, "toast", None)
        if toast is not None:
            toast(tr_n("{n} file written", "{n} files written", len(job.written)), title=title)
    return list(job.written)


async def merge(app: Any, command: Any) -> None:
    from navigator_plugin_pdftools.merge_dialog import MergeDialog

    manager, panel, pdfs = _pdfs(app)
    if len(pdfs) < 2:
        return
    chosen = await MergeDialog(pdfs).execute(app)
    if chosen is None:
        return
    order, name = chosen
    target = Path(panel.location.local) / name
    await run(app, manager, tr("Merge PDF Files"), lambda job, ask: pdfops.merge(order, target, job, ask))


async def split(app: Any, command: Any) -> None:
    manager, _panel, pdfs = _pdfs(app)

    def work(job: pdfops.PdfJob, ask: Any) -> None:
        for path in pdfs:
            pdfops.split(path, job, ask)

    await run(app, manager, tr("Split into Pages"), work)


async def extract(app: Any, command: Any) -> None:
    from navigator.widgets.shell.edit_line_dialog import EditLineDialog

    manager, _panel, pdfs = _pdfs(app)
    ranges = await EditLineDialog("", history="plugin_pdftools_pages", title=tr("Extract Pages"),
                                  caption=tr("~P~ages to extract (1-3,5,8-)")).execute(app)
    if not ranges or not ranges.strip():
        return

    def work(job: pdfops.PdfJob, ask: Any) -> None:
        for path in pdfs:
            pdfops.extract(path, ranges, job, ask)

    try:
        await asyncio.to_thread(lambda: [pdfops.parse_ranges(ranges, pdfops.page_count(path)) for path in pdfs])
    except (ValueError, pdfops.PdfError) as error:
        await _say(app, str(error))
        return
    await run(app, manager, tr("Extract Pages"), work)


async def rotate(app: Any, command: Any) -> None:
    from navigator_plugin_pdftools.rotate_dialog import RotateDialog

    manager, _panel, pdfs = _pdfs(app)
    chosen = await RotateDialog().execute(app)
    if chosen is None:
        return
    ranges, degrees, replace = chosen
    try:
        await asyncio.to_thread(lambda: [pdfops.parse_ranges(ranges, pdfops.page_count(path)) for path in pdfs])
    except (ValueError, pdfops.PdfError) as error:
        await _say(app, str(error))
        return

    def work(job: pdfops.PdfJob, ask: Any) -> None:
        for path in pdfs:
            pdfops.rotate(path, ranges, degrees, job, ask, replace=replace)

    await run(app, manager, tr("Rotate Pages"), work)


async def encrypt(app: Any, command: Any) -> None:
    from navigator.widgets.drives.password_dialog import PasswordDialog

    manager, _panel, pdfs = _pdfs(app)
    first = await PasswordDialog(tr("Password to open the PDF with"), title=tr("Encrypt PDF")).execute(app)
    if first is None or not first[0]:
        return
    again = await PasswordDialog(tr("The same password again"), title=tr("Encrypt PDF")).execute(app)
    if again is None:
        return
    if again[0] != first[0]:
        await _say(app, tr("The passwords differ"))
        return
    password = first[0]
    if not pdfops.aes_available():
        await _say(app, tr("The cryptography package is not installed: the PDF is locked with RC4, which is weak. "
                           "Install cryptography for AES-256."))

    def work(job: pdfops.PdfJob, ask: Any) -> None:
        for path in pdfs:
            pdfops.encrypt(path, password, job, ask)

    await run(app, manager, tr("Encrypt PDF"), work)


async def decrypt(app: Any, command: Any) -> None:
    from navigator.widgets.drives.password_dialog import PasswordDialog

    manager, _panel, pdfs = _pdfs(app)
    locked = [path for path in pdfs if await asyncio.to_thread(pdfops.is_encrypted, path)]
    if not locked:
        await _say(app, tr("None of the selected PDF files is encrypted"))
        return
    answer = await PasswordDialog(tr("Password of {name}").format(name=locked[0].name) if len(locked) == 1
                                  else tr("Password of the selected PDF files"), title=tr("Decrypt PDF")).execute(app)
    if answer is None:
        return
    password = answer[0]

    def work(job: pdfops.PdfJob, ask: Any) -> None:
        for path in locked:
            pdfops.decrypt(path, password, job, ask)

    await run(app, manager, tr("Decrypt PDF"), work)


def add_to_panel_menu(panel: Any, menu: Any) -> None:
    entry = panel.selected
    if entry is None or entry.is_dir or not entry.name.lower().endswith(".pdf") or not panel.location.is_local:
        return
    menu.add_line()
    menu.add_item(tr("PDF: rotate pages..."), RotatePages())
    menu.add_item(tr("PDF: extract pages..."), ExtractPages())


class PdfToolsPlugin(Plugin):
    """What ``plugin.toml``'s entry names."""

    def register(self) -> None:
        for command, handler in ((MergePdfs, merge), (SplitPdf, split), (ExtractPages, extract),
                                 (RotatePages, rotate), (EncryptPdf, encrypt), (DecryptPdf, decrypt)):
            self.host.register_command(command, handler, enables=enables, refusal=refusal)

    async def start(self, app: Any) -> None:
        from navigator.widgets.manager.panel import Panel

        host = self.host
        menu = host.add_menu_submenu(app.shell.menu.utilities, tr("PD~F~ tools"))
        for caption, command in ((tr("~M~erge..."), MergePdfs), (tr("~S~plit into pages"), SplitPdf),
                                 (tr("~E~xtract pages..."), ExtractPages), (tr("~R~otate pages..."), RotatePages),
                                 (tr("E~n~crypt..."), EncryptPdf), (tr("~D~ecrypt..."), DecryptPdf)):
            host.add_menu_item(menu, caption, command)
        host.contribute_context_menu(Panel, add_to_panel_menu)
