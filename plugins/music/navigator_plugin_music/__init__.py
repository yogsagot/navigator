"""Music for Navigator: songs' tags in the panels, renaming by them, and editing them.

A plugin (``plugin.toml``'s entry is :class:`MusicPlugin`) on mutagen
(:mod:`.audio`):

* columns *Artist*, *Album*, *Title*, *Track* and *Length*, and an order
  *by album* (album artist, album, disc, track) -- read only for a panel
  showing one of them (:mod:`.panel`, ``needs=``);
* *Rename by tags...*: Alt+A's box over the selected songs, each one's tags
  as ``[F:artist]``, ``[F:title]``, ``[F:track]``... (``multirename.Item.fields``),
  beginning with ``[F:track] - [F:title]`` -- its preview, checks and Undo;
* *Edit tags...*: one song's tags, or what the selected share, in a box;
  the fields changed written on a thread under a progress box, the
  ``file.write`` hook asked first, and File > Undo putting the old ones back.
"""

from __future__ import annotations

import asyncio
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from navkit.i18n import tr, tr_n
from navml.widgets.dialog.control import escape_caption
from navml.widgets.dialog.dialog import Dialog

from navigator.lib.file_ops.undo import PluginEntry
from navigator.lib.system.job import Job, Stopped
from navigator.plugin import Plugin

from navigator_plugin_music import audio, panel
from navigator_plugin_music.commands import EditTags, RenameByTags

ORIGIN = "plugin_music"
#: What *Rename by tags* begins with.
RENAME_MASK = "[F:track] - [F:title]"


def _songs(app: Any) -> tuple[Any, Any, list[Path]]:
    manager = getattr(app.shell, "active_manager", None)
    active = getattr(manager, "active_panel", None)
    if active is None or not active.location.is_local:
        return manager, active, []
    return manager, active, [Path(getattr(entry, "directory", None) or active.location.local) / entry.name
                             for entry in manager.selection(active)
                             if not entry.is_dir and audio.is_audio(entry.name)]


def refusal(app: Any, command: Any) -> str:
    if audio.available():
        return tr("mutagen is not installed: pip install mutagen")
    _manager, active, songs = _songs(app)
    if active is None or not active.location.is_local:
        return tr("Songs are worked on on this computer's disk only")
    if not songs:
        return tr("No song is selected")
    return ""


def enables(app: Any, command: Any) -> bool:
    return not refusal(app, command)


async def rename_by_tags(app: Any, command: Any) -> None:
    from navigator.lib.drives import Location
    from navigator.lib.file_ops import multirename

    manager, active, songs = _songs(app)
    if not songs:
        return

    def items() -> list[Any]:
        made = []
        for path in songs:
            found = audio.facts(path)
            place = Location.of(path.parent)
            made.append(multirename.Item(path.name, place, False, path.stat().st_mtime,
                                         place.name if not place.is_root else "", fields=audio.fields(found)))
        return made

    await manager.multi_rename(active, items=await asyncio.to_thread(items),
                               rule=multirename.Rule(name_mask=RENAME_MASK))


class TagJob(Job):
    def __init__(self) -> None:
        super().__init__()
        self.count = self.total = 0
        self.current = ""
        self.written: list[Path] = []
        self.failed: list[tuple[Path, str]] = []


def write_tags(targets: dict[Path, dict[str, str]], job: TagJob, ask: Any = None) -> None:
    """Each file's *targets* changes written; asked about all at once first."""
    if ask is not None:
        ask(list(targets), [True] * len(targets))
    job.total = len(targets)
    for path, changes in targets.items():
        job.wait_while_paused()
        if job.stopped:
            raise Stopped
        job.current = path.name
        try:
            audio.write(path, changes)
            audio.forget(path)
            job.written.append(path)
        except (OSError, ValueError) as error:
            job.failed.append((path, str(error)))
        job.count += 1


async def run_writes(app: Any, manager: Any, targets: dict[Path, dict[str, str]]) -> list[Path]:
    """*targets* written on a thread under a box; the ``file.write`` hook asked and told; failures said."""
    from navigator.lib.plugins import hooks
    from navigator.widgets.manager.find_progress import FindProgress

    job = TagJob()
    ask = hooks.asker(job, ORIGIN)
    running = asyncio.ensure_future(asyncio.to_thread(write_tags, targets, job, ask))

    def make_box() -> Any:
        box = FindProgress()
        box.title = tr("Edit Tags")
        box.count_row.visible = False
        return box

    def refresh(box: Any) -> None:
        box.directory = f"{job.count}/{job.total}  {job.current}"

    problem = ""
    try:
        await manager.watch_job(running, job, make_box, refresh, title=tr("Edit Tags"))
        await running
    except hooks.WriteRefused as refused:
        problem = str(refused)
    except Stopped:
        pass
    finally:
        if not running.done():
            job.stop()
    if job.written:
        hooks.told_writes(list(job.written), ORIGIN)
    for each in (manager.active_panel, manager.passive_panel):
        each.reload()
    if job.failed:
        problem = tr_n("{n} song could not be written:", "{n} songs could not be written:", len(job.failed)) + \
            "\n" + "\n".join(f"{path.name}: {reason}" for path, reason in job.failed[:8])
    if problem:
        app.shell.spawn(Dialog(title=tr("Edit Tags"), prompt=escape_caption(problem), buttons="ok").execute(app))
    return list(job.written)


@dataclass(frozen=True)
class TagsUndo(PluginEntry):
    """File > Undo of an edit of tags: each song's old values of the tags changed."""

    before: tuple[tuple[str, tuple[tuple[str, str], ...]], ...] = ()

    async def undo(self, manager: Any, panel_: Any) -> PluginEntry | None:
        targets = {Path(path): dict(values) for path, values in self.before}
        done = set(await run_writes(manager.application, manager, targets))
        left = tuple(each for each in self.before if Path(each[0]) not in done)
        return TagsUndo(self.owner, self.description, self.done, left) if left else None


def shared_tags(songs: list[Path]) -> dict[str, str]:
    """The tags every song has the same value of."""
    all_tags = [audio.facts(path).tags for path in songs]
    if not all_tags:
        return {}
    return {key: value for key, value in all_tags[0].items() if all(each.get(key) == value for each in all_tags[1:])}


class MusicPlugin(Plugin):
    """What ``plugin.toml``'s entry names."""

    def register(self) -> None:
        host = self.host
        columns = []
        for key, heading, width, caption in (("artist", tr("Artist"), 16, tr("A~r~tist")),
                                             ("album", tr("Album"), 16, tr("Alb~u~m")),
                                             ("title", tr("Title"), 20, tr("Tit~l~e")),
                                             ("track", tr("Track"), 5, tr("Tra~c~k")),
                                             ("length", tr("Length"), 6, tr("Le~n~gth"))):
            columns.append(host.register_panel_column(key, heading, width, panel.text(key), default=False,
                                                      caption=caption))
        order = host.register_panel_sort("album", tr("by al~b~um and track"), panel.album_key, column=columns[1])
        host.register_panel_annotator("tags", panel.annotate, needs=(*columns, order))
        host.register_command(EditTags, self.edit_tags, enables=enables, refusal=refusal)
        host.register_command(RenameByTags, rename_by_tags, enables=enables, refusal=refusal)

    async def start(self, app: Any) -> None:
        from navigator.widgets.manager.panel import Panel

        host = self.host
        menu = host.add_menu_submenu(app.shell.menu.utilities, tr("~M~usic tags"))
        host.add_menu_item(menu, tr("~E~dit tags..."), EditTags)
        host.add_menu_item(menu, tr("~R~ename by tags..."), RenameByTags)
        host.add_menu_item(app.shell.menu.file_rename_tools, tr("Rename by ~t~ags..."), RenameByTags)

        def add(host_panel: Any, popup: Any) -> None:
            entry = host_panel.selected
            if entry is None or entry.is_dir or not audio.is_audio(entry.name) or not host_panel.location.is_local:
                return
            popup.add_line()
            popup.add_item(tr("Music: edit tags..."), EditTags())

        host.contribute_context_menu(Panel, add)

    async def edit_tags(self, app: Any, command: Any) -> None:
        from navigator_plugin_music.tags_dialog import TagsDialog

        manager, _active, songs = _songs(app)
        if not songs:
            return
        shared = await asyncio.to_thread(shared_tags, songs)
        changes = await TagsDialog(shared, len(songs), songs[0].name).execute(app)
        if not changes:
            return
        before = await asyncio.to_thread(
            lambda: tuple((str(path), tuple((key, audio.facts(path).get(key)) for key in changes)) for path in songs))
        written = set(await run_writes(app, manager, {path: dict(changes) for path in songs}))
        undo = tuple(each for each in before if Path(each[0]) in written)
        if undo:
            description = tr_n("Take back the change of tags of {n} song?",
                               "Take back the change of tags of {n} songs?", len(undo))
            self.host.push_undo(TagsUndo(self.host.name, description, tr("Tags taken back"), undo))
