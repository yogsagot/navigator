# Inside Navigator

The file manager is a navkit application whose root widget is a navml component. This page maps where things are and
walks through the changes most often made: a command, a setting, a file operation.

## Where things live

| Path | What |
|---|---|
| `navigator/__main__.py` | `main()`, the command line, and [`Navigator`](../../reference/navigator/__main__.md#navigator), the application |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell), the root widget: console, desktop, menu bar, command line, key bar |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), the two-panel window, split into mixins by feature |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel), one file list |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | the commands, grouped with the widgets that handle them |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md), every section of `navigator.ini` |
| `navigator/lib/` | the models: drives, file operations, viewer, editor, configuration |
| `navigator/models/` | the database tables, one model document each |

**Never import a widget from `navigator.__main__`.** That module is already loaded as `__main__`, and importing it by
name builds a second copy of every class. Import each widget from its own module:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## Startup

`main()` does everything that touches the disk, in this order, then builds the application and runs it:

```python
load_settings(args.config)              # navigator.ini, written with defaults when missing
errorlog.open_log(...)                  # errors.log beside the database
seed_associations()                     # extensions.ini, viewers.ini, menu.ini...
load_keybindings()                      # keybindings.ini over the code's key tables
open_database(args.database)            # navigator.db
language.install(...)                   # the catalogues
plugins = load_plugins(...)             # found and registered, not started yet
app = Navigator(left, right, scheme, terminal=terminal)
app.plugins = plugins
app.run()
```

`Navigator.__init__` touches no disk, which is why a test can build one directly. It makes the `Shell`, which makes
the menu bar, the desktop and the first `Manager`. [`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start)
then restores a saved desktop, starts the timers, and starts the plugins last, without waiting for them.

From the application, the main objects are one attribute away:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## Panels

A panel shows one directory. Its place is [`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation),
a `Location`, which works for any drive; `Panel.path` is the same as a local `Path` and raises on any other drive.

```python
panel = app.manager.active_panel
panel.location             # Location: where the listing is
panel.items                # list of DirEntry, ".." first
panel.selected             # the DirEntry under the cursor
panel.marked               # frozenset of tagged names
panel.marked_entries       # the tagged DirEntry objects
app.manager.selection(panel)   # tagged entries, else the one at the cursor

panel.path = some_directory    # go there (a navigation, not a binding)
panel.reload()                 # read the directory again, keeping the cursor
```

The listing is read on a thread. Code that moves a panel and then reads `items` must wait for the read (in tests,
[`LISTED`](16-testing.md#waiting-for-work-on-a-thread)).

## Commands

A command is a small class, an `Event` subclass, named after DN's `cm*` command where there was one. It carries no
code; the handler is an `on_*` method named after it in snake case, on the widget that answers it.

```python
from dataclasses import dataclass

from navkit.commands import Command


class MakeDirectory(Command):           # handled by on_make_directory
    title = "MkDir"                     # its caption on the key bar


@dataclass(frozen=True, slots=True)
class Delete(Command):                  # fields make variants: Delete(by_key=True)
    title = "Del"
    by_key: bool = False
```

A key, a menu item, the key bar and the command palette all emit the command from the focused widget; the nearest
widget with a handler runs it. A command nobody handles is greyed out. See
[Events, commands and keys](05-events-commands-keys.md) for the mechanism.

## Adding a command, end to end

The example adds *Panel > Selection size* on Alt+Z to the file manager.

**1. The command**, in `navigator/widgets/manager/commands.py` (and its `__all__`):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. The handler.** A mixin method starts the work and returns at once; a handler never awaits a dialog.

```python
from navkit.i18n import tr, tr_n
from navml.widgets.dialog.dialog import Dialog


class Totals(_Base):                    # a Manager mixin, beside manager.py
    async def on_show_selection_size(self, event: ShowSelectionSize) -> bool:
        self.spawn(self.show_selection_size(self.active_panel))
        return True

    async def show_selection_size(self, panel) -> None:
        entries = self.selection(panel)
        size = sum(entry.size for entry in entries if not entry.is_dir)
        text = tr_n("{n} file, {size} bytes", "{n} files, {size} bytes", len(entries), size=size)
        await Dialog(title=tr("Selection"), prompt=text, buttons="ok").execute(self.application)
```

A one-liner can go in the markup's `commands:` section instead, as most of `manager.nml`'s do:
`ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. When it may run.** `refusal()` returns why not, or `""`; a menu item shows the reason as its tooltip.

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. The key and the menu item**, in `manager.nml`: a line in `keys:` and an entry in the Panel menu.

```nml
from navigator.widgets.manager.commands import ShowSelectionSize
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.sub_menu import SubMenu
from navml.widgets.window import Window

Manager(Window):
    keys:
        alt+z: ShowSelectionSize

    SubMenu: text='~P~anel', after='Utilities'
        id: panel_menu
        MenuItem: text='Selection si~z~e', command=ShowSelectionSize
            tooltip: "How many bytes the tagged files hold"
```

The item shows the key the table binds; `key='Alt-Z'` is only for a command no table binds. A command for the whole
application goes in `Navigator.keys` and `main_menu.nml` instead.

**5. Regenerate and check:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

The command's line in `keybindings.ini` is its class name in snake case, so renaming the class renames the user's
binding.

## Settings

Every setting is a field of a [`Section`](../../reference/navigator/settings.md#section) on the shared `SETTINGS`. A
value is reactive: code that reads it in an effect or a binding follows a change.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

In markup, bind to it: `visible: SETTINGS.editor.show_options`.

**Adding one** means a [`Setting`](../../reference/navigator/settings.md#setting) on the section, with the code that
reads it. The default's type decides how the file's text is parsed; `doc` is the comment in the file and the
tooltip on the setup page.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

A check box then needs its name at the end of the page's group tuple (`BEHAVIOR`, `DISPLAY`) and a caption at the end
of that `CheckBoxes`' `items` in the setup page's `.nml`. A new section is also added to `SECTIONS` and annotated on
`Settings`.

Changing and saving, as a setup dialog's OK does:

<!-- test -->
```python
from pathlib import Path

from navkit.reactive import effect
from navigator.settings import SETTINGS
from navigator.testing import settle


class Watcher:
    """The effect's owner: it lives as long as this object does."""


fm = SETTINGS.file_manager
seen = []
owner = Watcher()
follow = effect(owner, lambda _: seen.append(fm.beep_after_copy))

fm.beep_after_copy = True
settle()                                   # effects run between batches
assert seen == [False, True]

saved = SETTINGS.save(Path("navigator.ini").resolve(), section="file_manager")
assert "beep_after_copy = yes" in saved.read_text()

follow.dispose()
SETTINGS.reset()
```

`save(section=...)` re-reads the file and replaces only that section, so hand edits elsewhere survive. From a window
that saves often, use `navigator.settings.save_or_say(section, app)`, which reports a failure once.

## Drives and `Location`

Files may be on the disk, on a server, in an archive or in memory. A [`Location`](../../reference/navigator/lib/drives/location.md#location)
says where; the [drive](../../reference/navigator/lib/drives/base.md#drive) that `drive_of()` finds for it reads and
writes there. Code meant to work on any drive takes a `Location` and never calls `open()` or `os.*` on it.

<!-- test -->
```python
from pathlib import Path

from navigator.lib.drives import Location, RemoteLocation, drive_of, mount, unmount
from navigator.lib.drives.memory import MemoryDrive

drive = mount(MemoryDrive("demo"))         # the in-memory drive the tests use
try:
    readme = drive.make("/docs/readme.txt", "hello")
    assert str(readme) == "mem://demo/docs/readme.txt"
    assert Location.parse(str(readme)) == readme
    assert not readme.is_local

    folder = readme.parent
    assert drive_of(folder).names(folder) == ["readme.txt"]
    with drive_of(readme).open_read(readme) as file:
        assert file.read() == b"hello"

    try:
        readme.local                      # a local Path only on the disk
    except RemoteLocation:
        pass

    here = Location.of(Path("/tmp"))
    assert here.is_local and here.local == Path("/tmp")
finally:
    unmount(drive.site)
```

A drive declares what it can do; ask before offering a command:

```python
from navigator.lib.drives import DriveGone


def why_not_writable(panel) -> str:
    try:
        if not panel.drive.can("write"):
            return tr("The drive is read-only")
    except DriveGone:
        return tr("The connection is closed")
    return ""
```

## Doing a file operation

Two rules hold for anything that changes files:

- **Off the loop.** The work runs on a thread through [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress),
  which shows a progress box only if it takes long. The thread and the loop share a
  [`Job`](../../reference/navigator/lib/system/job.md#job): plain fields and a stop flag, never a widget or reactive state.
- **Through the `file.*` hooks.** Ask `before` (a plugin may refuse) and tell `after`, or a guard plugin is bypassed.
  The hooks are declared in `navigator/lib/plugins/hooks.py`.

A Manager method spawned by a handler, truncating the selected files:

```python
import os

from navkit.hooks import HOOKS
from navkit.i18n import tr
from navigator.lib.plugins.hooks import ask_writes, told_writes
from navigator.lib.system.job import Job
from navigator.lib.system.progress import run_with_progress
from navigator.widgets.editor.loading import progress_box


async def truncate_files(self, panel) -> None:
    paths = [panel.entry_location(entry).local for entry in self.selection(panel)]
    refused = await ask_writes([(path, True) for path in paths], "truncate")
    if refused:
        self.application.root.toast(refused, title=tr("Truncate"))
        return

    job = Job()
    job.position, job.total, job.cancellable = 0, len(paths), True

    def work() -> list:                    # on a thread: no widgets here
        done = []
        for path in paths:
            if job.stopped:
                break
            os.truncate(path, 0)
            done.append(path)
            job.position += 1
        return done

    done = await run_with_progress(self.application, work, job, lambda: progress_box(job, tr("Truncating")))
    told_writes(done, "truncate")
    panel.reload()
```

An operation with a hook of its own (copy, erase, mkdir, rename...) uses `HOOKS.before(name, **payload)` and
`HOOKS.fire(name, **payload)` directly, as F7 does:

<!-- test -->
```python
import asyncio
from pathlib import Path

from navkit.hooks import HOOKS
from navigator.lib.drives import Location
from navigator.widgets.file_ops.make_directory import make_directory_in

base = Path(".").resolve()
told = []


def no_tmp(call):
    if call["name"].startswith("tmp"):
        call.veto("No tmp directories here")


guard = HOOKS.on("file.mkdir", no_tmp, phase="before")
watch = HOOKS.on("file.mkdir", lambda call: told.append(call["made"]))
try:
    assert asyncio.run(make_directory_in(None, base, "tmp1")) is None    # refused
    made = asyncio.run(make_directory_in(None, base, "docs/2026"))
finally:
    guard.cancel()
    watch.cancel()

assert not (base / "tmp1").exists()
assert made.made == [Location.of(base / "docs"), Location.of(base / "docs" / "2026")]
assert told == [made.made]
```

A worker that has to ask from its thread uses `navigator.lib.plugins.hooks.asker(job, origin)`, which puts the
question to the loop through the job. Long-running copy and erase jobs are the fuller examples:
`navigator/lib/file_ops/filecopy.py` and `fileerase.py`.

## Models and the database

Navigator's tables are model documents under `navigator/models/`, one directory each, built like any component:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

Use them through the class; the database is opened in `main()`, and each test gets an empty `:memory:` one.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

Queries are quick but still disk access: from a handler, keep them few, and do bulk work on a thread.
[The database](12-database.md) covers models, queries and migration.
