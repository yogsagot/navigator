<!-- source: c908dedc028d -->
# Sa loob ng Navigator

Ang file manager ay isang navkit application na ang root widget ay isang navml component. Ipinapakita ng pahinang ito
kung nasaan ang mga bagay at isa-isang tinatalakay ang mga pagbabagong pinakamadalas gawin: isang utos, isang setting,
isang operasyon sa file.

## Kung nasaan ang mga bagay

| Path | Ano |
|---|---|
| `navigator/__main__.py` | `main()`, ang command line, at ang [`Navigator`](../../reference/navigator/__main__.md#navigator), ang application |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell), ang root widget: console, desktop, menu bar, command line, key bar |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), ang window na may dalawang panel, hinati sa mga mixin ayon sa feature |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel), isang listahan ng file |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | ang mga utos, nakagrupo kasama ng mga widget na humahawak sa mga ito |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md), bawat section ng `navigator.ini` |
| `navigator/lib/` | ang mga model: mga drive, mga operasyon sa file, viewer, editor, configuration |
| `navigator/models/` | ang mga table ng database, tig-iisang model document |

**Huwag kailanman mag-import ng widget mula sa `navigator.__main__`.** Naka-load na ang module na iyon bilang
`__main__`, at ang pag-import dito ayon sa pangalan ay gumagawa ng pangalawang kopya ng bawat class. I-import ang bawat
widget mula sa sarili nitong module:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## Pagsisimula

Ginagawa ng `main()` ang lahat ng humahawak sa disk, sa ganitong pagkakasunod, saka binubuo ang application at
pinapatakbo ito:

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

Walang hinahawakang disk ang `Navigator.__init__`, kaya puwedeng direktang bumuo nito ang isang test. Ginagawa nito ang
`Shell`, na gumagawa ng menu bar, ng desktop at ng unang `Manager`. Pagkatapos, ibinabalik ng
[`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start) ang naka-save na desktop, sinisimulan
ang mga timer, at sinisimulan ang mga plugin sa huli, nang hindi hinihintay ang mga ito.

Mula sa application, isang attribute lang ang layo ng mga pangunahing object:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## Mga panel

Isang direktoryo ang ipinapakita ng panel. Ang lugar nito ay ang
[`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation), isang `Location`, na gumagana
sa anumang drive; ang `Panel.path` ay ang parehong lugar bilang lokal na `Path` at nagre-raise ng exception sa anumang
ibang drive.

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

Binabasa ang listahan sa isang thread. Ang code na naglilipat ng panel at saka nagbabasa ng `items` ay dapat maghintay
sa pagbasa (sa mga test, [`LISTED`](16-testing.md#paghihintay-sa-gawain-sa-isang-thread)).

## Mga utos

Ang utos ay isang maliit na class, subclass ng `Event`, na ipinangalan sa `cm*` na utos ng DN kung mayroon. Wala itong
dalang code; ang handler ay isang `on_*` na method na ipinangalan dito sa snake case, sa widget na sumasagot dito.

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

Ang key, ang item ng menu, ang key bar at ang command palette ay pare-parehong nag-e-emit ng utos mula sa widget na may
focus; ang pinakamalapit na widget na may handler ang nagpapatakbo nito. Nagiging kulay-abo ang utos na walang
humahawak. Tingnan ang [Mga event, utos at key](05-events-commands-keys.md) para sa mekanismo.

## Pagdaragdag ng utos, mula simula hanggang dulo

Idinadagdag ng halimbawa ang *Panel > Laki ng pagpili* sa Alt+Z sa file manager.

**1. Ang utos**, sa `navigator/widgets/manager/commands.py` (at sa `__all__` nito):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. Ang handler.** Sinisimulan ng mixin method ang gawain at agad na bumabalik; hindi kailanman nag-a-await ng dialog
ang handler.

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

Ang one-liner ay puwedeng ilagay sa section na `commands:` ng markup sa halip, gaya ng karamihan sa `manager.nml`:
`ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. Kung kailan ito puwedeng tumakbo.** Ibinabalik ng `refusal()` ang dahilan kung bakit hindi, o `""`; ipinapakita ng
item ng menu ang dahilan bilang tooltip nito.

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. Ang key at ang item ng menu**, sa `manager.nml`: isang linya sa `keys:` at isang entry sa menu na Panel.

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

Ipinapakita ng item ang key na bina-bind ng table; ang `key='Alt-Z'` ay para lang sa utos na walang table na
nagbi-bind. Ang utos para sa buong application ay nasa `Navigator.keys` at `main_menu.nml` sa halip.

**5. I-regenerate at suriin:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

Ang linya ng utos sa `keybindings.ini` ay ang pangalan ng class nito sa snake case, kaya ang pagpapalit ng pangalan ng
class ay nagpapalit ng pangalan ng binding ng user.

## Mga setting

Bawat setting ay field ng isang [`Section`](../../reference/navigator/settings.md#section) sa pinagsasaluhang
`SETTINGS`. Reactive ang value: sumusunod sa pagbabago ang code na nagbabasa nito sa isang effect o binding.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

Sa markup, i-bind ito: `visible: SETTINGS.editor.show_options`.

**Ang pagdaragdag ng isa** ay nangangahulugang isang [`Setting`](../../reference/navigator/settings.md#setting) sa
section, kasama ang code na nagbabasa nito. Ang type ng default ang nagpapasya kung paano pina-parse ang teksto ng file;
ang `doc` ang comment sa file at ang tooltip sa pahina ng setup.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

Kailangan naman ng check box ang pangalan nito sa dulo ng group tuple ng pahina (`BEHAVIOR`, `DISPLAY`) at isang caption
sa dulo ng `items` ng `CheckBoxes` na iyon sa `.nml` ng pahina ng setup. Ang bagong section ay idinadagdag din sa
`SECTIONS` at ina-annotate sa `Settings`.

Pagbabago at pag-save, gaya ng ginagawa ng OK ng isang setup dialog:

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

Binabasa muli ng `save(section=...)` ang file at pinapalitan lang ang section na iyon, kaya nananatili ang mga manwal na
pagbabago sa ibang bahagi. Mula sa window na madalas mag-save, gamitin ang
`navigator.settings.save_or_say(section, app)`, na minsan lang nag-uulat ng pagkabigo.

## Mga drive at `Location`

Ang mga file ay maaaring nasa disk, sa server, sa archive o sa memory. Sinasabi ng isang
[`Location`](../../reference/navigator/lib/drives/location.md#location) kung saan; ang
[drive](../../reference/navigator/lib/drives/base.md#drive) na nahahanap ng `drive_of()` para dito ang nagbabasa at
nagsusulat doon. Ang code na dapat gumana sa anumang drive ay tumatanggap ng `Location` at hindi kailanman tumatawag ng
`open()` o `os.*` dito.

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

Idinedeklara ng drive kung ano ang kaya nito; itanong muna bago mag-alok ng utos:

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

## Paggawa ng operasyon sa file

Dalawang panuntunan ang umiiral para sa anumang nagbabago ng mga file:

- **Wala sa loop.** Tumatakbo ang gawain sa isang thread sa pamamagitan ng
  [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress), na nagpapakita lang ng
  progress box kung matagal ito. Pinagsasaluhan ng thread at ng loop ang isang
  [`Job`](../../reference/navigator/lib/system/job.md#job): mga simpleng field at isang stop flag, hindi kailanman
  widget o reactive na state.
- **Sa pamamagitan ng mga hook na `file.*`.** Itanong sa `before` (maaaring tumanggi ang isang plugin) at sabihin sa
  `after`, kung hindi ay nalalampasan ang isang guard plugin. Idinedeklara ang mga hook sa
  `navigator/lib/plugins/hooks.py`.

Isang method ng Manager na sini-spawn ng handler, na nagta-truncate ng mga napiling file:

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

Ang operasyong may sariling hook (copy, erase, mkdir, rename...) ay direktang gumagamit ng
`HOOKS.before(name, **payload)` at `HOOKS.fire(name, **payload)`, gaya ng ginagawa ng F7:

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

Ang worker na kailangang magtanong mula sa thread nito ay gumagamit ng `navigator.lib.plugins.hooks.asker(job, origin)`,
na naghahatid ng tanong sa loop sa pamamagitan ng job. Ang matagalang mga job ng copy at erase ang mas buong halimbawa:
`navigator/lib/file_ops/filecopy.py` at `fileerase.py`.

## Mga model at ang database

Ang mga table ng Navigator ay mga model document sa ilalim ng `navigator/models/`, tig-iisang direktoryo, na binubuo
gaya ng anumang component:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

Gamitin ang mga ito sa pamamagitan ng class; binubuksan ang database sa `main()`, at bawat test ay may sariling walang
lamang `:memory:` na database.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

Mabilis ang mga query pero access pa rin sa disk: mula sa handler, kaunti lang ang gawin, at gawin sa thread ang
maramihang gawain. Tinatalakay ng [Ang database](12-database.md) ang mga model, query at migration.
