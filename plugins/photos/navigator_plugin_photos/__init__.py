"""Photos for Navigator: what a picture's EXIF says, in the panels, and work
on many pictures at once.

A plugin (``plugin.toml``'s entry is :class:`PhotosPlugin`) that needs Pillow:

* columns *Taken*, *Camera* and *Pixels*, and an order *by date taken*
  (:mod:`.panel`) -- read only for a panel showing one of them;
* *Rename by date taken...*: Alt+A's own box (``Manager.multi_rename``)
  with each picture's date taken as its time and ``[Y]-[M]-[D]_[h][m][s]``
  to begin with, so its preview, checks, hook and Undo are Alt+A's;
* *Transform pictures...* (:mod:`.transform`): upright, smaller, without
  metadata, in another format -- on a thread under a progress box
  (``Manager.watch_job``), asking the ``file.write`` hook first.

Without Pillow the plugin loads and its commands are greyed, saying so.
"""

from __future__ import annotations

import asyncio
from pathlib import Path
from typing import Any

from navkit.i18n import tr, tr_n

from navigator.plugin import Plugin

from navigator_plugin_photos import exif, panel
from navigator_plugin_photos.commands import RenameByDateTaken, TransformPictures

#: The rule *Rename by date taken* begins with.
DATE_MASK = "[Y]-[M]-[D]_[h][m][s]"


def _pictures(app: Any) -> tuple[Any, Any, list[Any]]:
    """The file manager, the active panel, and the selection's pictures on the disk."""
    manager = getattr(app.shell, "active_manager", None)
    active = getattr(manager, "active_panel", None)
    if active is None or not active.location.is_local:
        return manager, active, []
    return manager, active, [entry for entry in manager.selection(active)
                             if not entry.is_dir and exif.is_picture(entry.name)]


def _path(active: Any, entry: Any) -> Path:
    return Path(getattr(entry, "directory", None) or active.location.local) / entry.name


def refusal(app: Any, command: Any) -> str:
    """Why the commands are greyed: no Pillow, or no picture selected on the disk."""
    missing = exif.available()
    if missing:
        return tr("Pillow is not installed: pip install Pillow")
    _manager, active, pictures = _pictures(app)
    if active is None or not active.location.is_local:
        return tr("Pictures are worked on on this computer's disk only")
    if not pictures:
        return tr("No picture is selected")
    return ""


def enables(app: Any, command: Any) -> bool:
    return not refusal(app, command)


async def rename_by_date(app: Any, command: Any) -> None:
    """Alt+A's box over the selected pictures, each one's date taken (else its file time) as its time."""
    from navigator.lib.drives import Location
    from navigator.lib.file_ops import multirename

    manager, active, pictures = _pictures(app)
    if not pictures:
        return

    def items() -> list[Any]:
        made = []
        for entry in pictures:
            path = _path(active, entry)
            taken = exif.facts(path).taken
            place = Location.of(path.parent)
            made.append(multirename.Item(entry.name, place, False, taken if taken is not None else entry.mtime,
                                         place.name if not place.is_root else ""))
        return made

    found = await asyncio.to_thread(items)
    await manager.multi_rename(active, items=found, rule=multirename.Rule(name_mask=DATE_MASK))


class PhotosPlugin(Plugin):
    """What ``plugin.toml``'s entry names."""

    def register(self) -> None:
        host = self.host
        self.plan: Any = None
        taken = host.register_panel_column("taken", tr("Taken"), 16, panel.taken_text, default=False,
                                           caption=tr("Date ~t~aken"))
        camera = host.register_panel_column("camera", tr("Camera"), 16, panel.camera_text, default=False,
                                            caption=tr("Ca~m~era"))
        pixels = host.register_panel_column("pixels", tr("Pixels"), 11, panel.size_text, default=False,
                                            caption=tr("~P~ixels"))
        order = host.register_panel_sort("taken", tr("by date ta~k~en"), panel.taken_key, column=taken)
        host.register_panel_annotator("exif", panel.annotate, needs=(taken, camera, pixels, order))
        host.register_command(RenameByDateTaken, rename_by_date, enables=enables, refusal=refusal)
        host.register_command(TransformPictures, self.transform, enables=enables, refusal=refusal)

    async def start(self, app: Any) -> None:
        from navigator.widgets.manager.panel import Panel

        host = self.host
        menu = host.add_menu_submenu(app.shell.menu.utilities, tr("Photos (E~x~IF)"))
        host.add_menu_item(menu, tr("~R~ename by date taken..."), RenameByDateTaken)
        host.add_menu_item(menu, tr("~T~ransform pictures..."), TransformPictures)

        def add(host_panel: Any, popup: Any) -> None:
            entry = host_panel.selected
            if entry is None or entry.is_dir or not exif.is_picture(entry.name) or not host_panel.location.is_local:
                return
            popup.add_line()
            popup.add_item(tr("Rename by date ta~k~en..."), RenameByDateTaken())
            popup.add_item(tr("Trans~f~orm pictures..."), TransformPictures())

        host.contribute_context_menu(Panel, add)

    async def transform(self, app: Any, command: Any) -> None:
        """*Transform pictures...*: the box, then the work on a thread under a progress box."""
        from navml.widgets.dialog.control import escape_caption
        from navml.widgets.dialog.dialog import Dialog

        from navigator.lib.plugins import hooks
        from navigator.widgets.manager.find_progress import FindProgress

        from navigator_plugin_photos import transform
        from navigator_plugin_photos.transform_dialog import TransformDialog

        manager, active, pictures = _pictures(app)
        if not pictures:
            return
        plan = await TransformDialog(self.plan).execute(app)
        if plan is None:
            return
        self.plan = plan
        paths = [_path(active, entry) for entry in pictures]
        job = transform.TransformJob()
        ask = hooks.asker(job, transform.ORIGIN)
        work = asyncio.ensure_future(asyncio.to_thread(transform.run, paths, plan, job, ask))

        def make_box() -> Any:
            box = FindProgress()
            box.title = tr("Transform Pictures")
            box.count_row.visible = False
            return box

        def refresh(box: Any) -> None:
            box.directory = f"{job.count}/{job.total}  {job.current}"

        problem = ""
        try:
            await manager.watch_job(work, job, make_box, refresh, title=tr("Transform Pictures"))
            await work
        except hooks.WriteRefused as refused:
            problem = str(refused)
        except Exception as error:  # Stopped, or the worker's own failure
            from navigator.lib.system.job import Stopped

            if not isinstance(error, Stopped):
                problem = str(error)
        finally:
            if not work.done():
                job.stop()
        if job.written:
            hooks.told_writes(list(job.written), transform.ORIGIN)
        for each in (manager.active_panel, manager.passive_panel):
            each.reload()
        if job.failed:
            names = "\n".join(f"{path.name}: {reason}" for path, reason in job.failed[:8])
            problem = tr_n("{n} picture could not be transformed:", "{n} pictures could not be transformed:",
                           len(job.failed)) + "\n" + names
        if problem:
            app.shell.spawn(Dialog(title=tr("Transform Pictures"), prompt=escape_caption(problem),
                                   buttons="ok").execute(app))
