<!-- source: c908dedc028d -->
# Navigator ji hundir ve

Rêveberê pelan sepaneke navkit e ku widgeta wê ya kok (root widget) pêkhateyeke navml e. Ev rûpel nîşan dide ka tişt li ku ne, û gav bi gav di guhertinên ku herî zêde tên kirin re derbas dibe: fermanek, mîhengek, karekî pelan.

## Tişt li ku ne

| Rê | Çi |
|---|---|
| `navigator/__main__.py` | `main()`, rêza fermanê, û [`Navigator`](../../reference/navigator/__main__.md#navigator), sepan |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell), widgeta kok: konsol, sermaseya karê, rêza menuyê, rêza fermanê, rêza bişkojkan |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), paceya du-panelî, li gorî karan di nav mixinan de hatiye parçekirin |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel), lîsteyeke pelan |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | ferman, bi widgetên ku wan bi rê ve dibin re hatine komkirin |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md), her beşa `navigator.ini` |
| `navigator/lib/` | model: dîsk, karên pelan, nîşander, edîtor, veavakirin |
| `navigator/models/` | tabloyên danegehê, her yek belgeyeke modelê (model document) |

**Tu caran widgetekê ji `navigator.__main__` import neke.** Ew modul jixwe wekî `__main__` hatiye barkirin, û importkirina wê bi navê wê kopiyeke duyem a her class-ê ava dike. Her widgetê ji modula wê ya xwe import bike:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## Destpêk

`main()` her tiştê ku dest dide dîskê bi vê rêzê dike, paşê sepanê ava dike û dixebitîne:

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

`Navigator.__init__` dest nade dîskê, loma testek dikare yekê rasterast ava bike. Ew `Shell` ava dike, ku rêza menuyê, sermaseya karê û `Manager`-a yekem ava dike. Paşê [`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start) sermaseyeke tomarkirî vedigerîne, demjimêran (timers) dide destpêkirin, û herî dawî pêvekan dide destpêkirin, bêyî ku li benda wan bimîne.

Ji sepanê, objeyên sereke tenê yek atrîbut dûr in:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## Panel

Panelek peldankekê nîşan dide. Cihê wê [`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation) e, `Location`-ek ku li ser her dîskê dixebite; `Panel.path` heman tişt e wekî `Path`-eke herêmî, û li ser her dîskeke din îstîsnayekê davêje.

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

Lîste li ser threadekê tê xwendin. Koda ku panelekê dibe cihekî din û paşê `items` dixwîne divê li benda xwendinê bimîne (di testan de, [`LISTED`](16-testing.md#li-benda-karê-li-ser-threadekê)).

## Ferman

Ferman class-eke biçûk e, subclass-eke `Event`, ku li cihê ku hebû li gorî fermana `cm*` ya DN tê navkirin. Kod tê de tune; handler metodeke `on_*` e ku navê wê navê fermanê bi snake case e, li ser widgeta ku bersiva wê dide.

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

Bişkojkek, tomareke menuyê, rêza bişkojkan û paleta fermanan (command palette) hemû fermanê ji widgeta di fokusê de dişînin (emit); widgeta herî nêzîk a ku handlerê wê heye wê dixebitîne. Fermanek ku kes bi rê ve nabe gewr dibe. Ji bo mekanîzmayê binêre [Bûyer, ferman û bişkojk](05-events-commands-keys.md).

## Zêdekirina fermanekê, ji serî heta dawî

Mînak *Panel > Mezinahiya hilbijartinê* li ser Alt+Z li rêveberê pelan zêde dike.

**1. Ferman**, di `navigator/widgets/manager/commands.py` de (û di `__all__`-a wê de):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. Handler.** Metodeke mixinê kar dide destpêkirin û tavilê vedigere; handler tu caran li benda diyalogekê namîne (await).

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

Handlerekî yek-rêzî dikare li şûna wê di beşa `commands:` a nîşankirinê de be, wekî piraniya handlerên `manager.nml`: `ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. Kengê dikare bixebite.** `refusal()` sedema ku nabe vedigerîne, an `""`; tomareke menuyê sedemê wekî tooltipa xwe nîşan dide.

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. Bişkojk û tomara menuyê**, di `manager.nml` de: rêzek di `keys:` de û tomarek di menuya Panel de.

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

Tomar bişkojka ku tablo girê dide nîşan dide; `key='Alt-Z'` tenê ji bo fermanekê ye ku tu tablo wê girê nade. Fermanek ji bo tevahiya sepanê li şûna wê dikeve `Navigator.keys` û `main_menu.nml`.

**5. Dîsa çêke û kontrol bike:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

Rêza fermanê di `keybindings.ini` de navê class-a wê bi snake case e, ji ber vê guhertina navê class-ê navê girêdana bikarhêner jî diguherîne.

## Mîheng

Her mîheng zeviyeke (field) [`Section`](../../reference/navigator/settings.md#section)-ekê ye li ser `SETTINGS`-a hevpar. Nirx reaktîf e: koda ku wê di bandorekê (effect) an girêdanekê de dixwîne guhertinê dişopîne.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

Di nîşankirinê de, pê ve girê bide: `visible: SETTINGS.editor.show_options`.

**Zêdekirina yekê** tê wateya [`Setting`](../../reference/navigator/settings.md#setting)-ekê li ser beşê, bi koda ku wê dixwîne. Cureyê nirxa destpêkê (default) diyar dike ka nivîsa pelê çawa tê parse kirin; `doc` şîroveya di pelê de û tooltipa li ser rûpela mîhengan e.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

Paşê qutiyeke nîşankirinê hewceyî navê xwe li dawiya tuple-a komê ya rûpelê (`BEHAVIOR`, `DISPLAY`) û sernavekî li dawiya `items`-a wê `CheckBoxes`-ê di `.nml`-a rûpela mîhengan de ye. Beşeke nû jî li `SECTIONS` tê zêdekirin û li ser `Settings` wekî annotation tê nivîsandin.

Guhertin û tomarkirin, wekî ku OK-ya diyalogeke mîhengan dike:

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

`save(section=...)` pelê dîsa dixwîne û tenê wê beşê diguherîne, ji ber vê guhertinên bi destan li cihên din dimînin. Ji paceyeke ku pir caran tomar dike, `navigator.settings.save_or_say(section, app)` bi kar bîne, ku têkçûnekê tenê carekê radigihîne.

## Dîsk û `Location`

Pel dikarin li ser dîska herêmî, li ser serverekê, di arşîvekê de an di bîrê (memory) de bin. [`Location`](../../reference/navigator/lib/drives/location.md#location)-ek dibêje li ku; ew [dîsk](../../reference/navigator/lib/drives/base.md#drive) ku `drive_of()` jê re dibîne li wir dixwîne û dinivîse. Koda ku divê li ser her dîskê bixebite `Location`-ekê distîne û qet `open()` an `os.*` li ser wê bang nake.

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

Dîsk diyar dike ka çi dikare bike; berî ku fermanekê pêşkêş bikî, jê bipirse:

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

## Kirina karekî pelan

Ji bo her tiştê ku pelan diguherîne du qayde derbas dibin:

- **Ji xeleka bûyeran (event loop) dûr.** Kar li ser threadekê bi [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress) dixebite, ku tenê heke dirêj bikişîne qutiyeke pêşveçûnê nîşan dide. Thread û xeleka bûyeran [`Job`](../../reference/navigator/lib/system/job.md#job)-ekê parve dikin: zeviyên sade û alayeke rawestanê (stop flag), qet widgetek an rewşeke reaktîf na.
- **Bi rêya hookên `file.*`.** Ji `before` bipirse (pêvekek dikare red bike) û ji `after` re bêje, an na pêvekeke parastinê (guard) tê derbaskirin. Hook di `navigator/lib/plugins/hooks.py` de hatine diyarkirin.

Metodeke Manager ku handlerek wê spawn dike û pelên hilbijartî vala dike (truncate):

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

Karekî ku hooka wê ya xwe heye (kopîkirin, jêbirin, mkdir, navguhertin...) `HOOKS.before(name, **payload)` û `HOOKS.fire(name, **payload)` rasterast bi kar tîne, wekî ku F7 dike:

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

Workerek ku divê ji threada xwe pirsekê bike `navigator.lib.plugins.hooks.asker(job, origin)` bi kar tîne, ku pirsê bi rêya jobê digihîne xeleka bûyeran. Karên dirêj ên kopîkirin û jêbirinê mînakên berfirehtir in: `navigator/lib/file_ops/filecopy.py` û `fileerase.py`.

## Model û danegeh

Tabloyên Navigator belgeyên modelê ne di bin `navigator/models/` de, her yek peldankek, û wekî her pêkhateyê tên avakirin:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

Wan bi rêya class-a wan bi kar bîne; danegeh di `main()` de tê vekirin, û her test yekê vala ya `:memory:` distîne.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

Pirs (query) bilez in, lê dîsa jî gihîştina dîskê ne: ji handlerekê wan kêm bihêle, û karê girs li ser threadekê bike. [Danegeh](12-database.md) model, pirs û koçberiyê (migration) vedigire.
