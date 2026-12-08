"""Tagging the selection and finding by tag: what the commands do.

Tags are written through ``Manager.apply_attributes`` -- one
``fileattr.AttrRequest`` for each set of tags the files end up with -- so a
change of tags is a change of attributes as Alt+E's is: the
``file.attributes`` hook asked and told (a guard plugin may refuse it),
*As root* offered where it is refused, a progress box for a long one.  What
was there before goes on File > Undo's history.
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from navkit.i18n import tr, tr_n

from navigator.lib.file_ops.undo import PluginEntry

from navigator_plugin_tags import xdgtags

#: The history the *Tag* and *Find by tag* boxes keep what was typed in.
HISTORY = "plugin_tags_names"


def selected_paths(manager: Any) -> list[Path]:
    """The selection's files on the disk -- tagged ones, else the one at the cursor."""
    panel = manager.active_panel
    if panel is None or not panel.location.is_local:
        return []
    found = []
    for entry in manager.selection(panel):
        if entry.name == "..":
            continue
        directory = getattr(entry, "directory", None) or panel.location.local
        found.append(Path(directory) / entry.name)
    return found


def common_tags(current: dict[Path, list[str]]) -> list[str]:
    """The tags every file has, in the first file's order."""
    lists = list(current.values())
    if not lists:
        return []
    return [tag for tag in lists[0] if all(tag in each for each in lists[1:])]


def changed(current: dict[Path, list[str]], typed: list[str]) -> dict[Path, list[str]]:
    """Each file's tags once *typed* replaces what they all had (:func:`common_tags`):
    what is new added, what was dropped taken off, a file's other tags kept."""
    common = common_tags(current)
    added = [tag for tag in typed if tag not in common]
    removed = {tag for tag in common if tag not in typed}
    result = {}
    for path, tags in current.items():
        kept = [tag for tag in tags if tag not in removed]
        result[path] = kept + [tag for tag in added if tag not in kept]
    return result


def requests(targets: dict[Path, list[str]]) -> list[Any]:
    """The ``AttrRequest``s that give each file its tags: one per distinct list."""
    from navigator.lib.file_ops.fileattr import AttrRequest

    groups: dict[tuple[str, ...], list[Path]] = {}
    for path, tags in targets.items():
        groups.setdefault(tuple(tags), []).append(path)
    made = []
    for tags, paths in groups.items():
        if tags:
            made.append(AttrRequest(paths, xattr_set={xdgtags.ATTRIBUTE: xdgtags.encode(list(tags))}))
        else:
            made.append(AttrRequest(paths, xattr_remove={xdgtags.ATTRIBUTE}))
    return made


async def write(manager: Any, targets: dict[Path, list[str]]) -> list[Path]:
    """*targets* written through ``apply_attributes``; the files changed."""
    done: list[Path] = []
    for request in requests(targets):
        done += await manager.apply_attributes(request, title=tr("Tags"), untag=False)
    return done


@dataclass(frozen=True)
class TagsUndo(PluginEntry):
    """File > Undo of a change of tags: each file's tags as they were."""

    before: tuple[tuple[str, tuple[str, ...]], ...] = ()

    async def undo(self, manager: Any, panel: Any) -> PluginEntry | None:
        targets = {Path(path): list(tags) for path, tags in self.before}
        done = set(await write(manager, targets))
        left = tuple((path, tags) for path, tags in self.before if Path(path) not in done)
        if left:
            return TagsUndo(self.owner, self.description, self.done, left)
        return None


async def tag_selection(plugin: Any, app: Any) -> None:
    """*Tag...*: the tags the selection shares, to change; then each file's tags changed to match."""
    import asyncio

    from navml.widgets.dialog.dialog import Dialog

    from navigator.widgets.shell.edit_line_dialog import EditLineDialog

    manager = app.shell.active_manager
    paths = selected_paths(manager) if manager is not None else []
    if not paths:
        return
    current = await asyncio.to_thread(lambda: {path: xdgtags.read(path) for path in paths})
    title = tr("Tags") if len(paths) > 1 else tr("Tags of {name}").format(name=paths[0].name)
    text = await EditLineDialog(", ".join(common_tags(current)), history=HISTORY, title=title,
                                caption=tr("~T~ags, separated by commas")).execute(app)
    if text is None:
        return
    typed = xdgtags.parse(text)
    targets = changed(current, typed)
    targets = {path: tags for path, tags in targets.items() if tags != current[path]}
    if not targets:
        return
    try:
        requests(targets)
    except ValueError:
        await Dialog(title=tr("Tags"), prompt=tr("A tag cannot hold a comma"), buttons="ok").execute(app)
        return
    done = set(await write(manager, targets))
    before = tuple((str(path), tuple(current[path])) for path in targets if path in done)
    if before:
        description = tr_n("Take back the change of tags of {n} file?",
                           "Take back the change of tags of {n} files?", len(before))
        plugin.host.push_undo(TagsUndo(plugin.host.name, description, tr("Tags taken back"), before))


def find(start: Path, tag: str, job: Any) -> list[Any]:
    """On a thread: every file and directory under *start* holding *tag*, as panel entries."""
    from navigator.lib.drives.listing import entry_at

    found = []
    wanted = tag.casefold()
    for directory, names, files in os.walk(start):
        if job.stopped:
            break
        job.path = directory
        for name in [*names, *files]:
            path = Path(directory) / name
            if any(each.casefold() == wanted for each in xdgtags.read(path)):
                entry = entry_at(path, path.parent)
                if entry is not None:
                    found.append(entry)
                    job.position = len(found)
        # Links to directories are not walked into (os.walk's default): a loop cannot catch it.
    return found


async def find_by_tag(app: Any) -> None:
    """*Find by tag...*: the tag asked for, the panel's directory searched on a thread, the files shown as a listing."""
    from navml.widgets.dialog.dialog import Dialog

    from navigator.lib.system.progress import run_with_progress
    from navigator.widgets.editor.loading import FileJob, progress_box, refresh_box
    from navigator.widgets.shell.edit_line_dialog import EditLineDialog

    manager = app.shell.active_manager
    panel = manager.active_panel if manager is not None else None
    if panel is None or not panel.location.is_local:
        return
    text = await EditLineDialog("", history=HISTORY, title=tr("Find by tag"), caption=tr("~T~ag")).execute(app)
    tags = xdgtags.parse(text or "")
    if not tags:
        return
    tag = tags[0]
    start = Path(panel.path)
    job = FileJob()
    found = await run_with_progress(app, lambda: find(start, tag, job), job,
                                    lambda: progress_box(job, tr("Searching")), refresh_box(job))
    if job.stopped or panel.location.local != start:
        return
    if not found:
        await Dialog(title=tr("Find by tag"), prompt=tr("No files are tagged {tag}").format(tag=tag),
                     buttons="ok").execute(app)
        return
    manager.show_listing(panel, tr("Tag: {tag}").format(tag=tag), found)
