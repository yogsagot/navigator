<!-- source: c908dedc028d -->
# Navigator að innan

Skráastjórinn er navkit-forrit þar sem rótarviðmótshlutinn er navml-íhlutur. Þessi síða sýnir hvar hlutirnir eru og
fer í gegnum þær breytingar sem oftast eru gerðar: skipun, stillingu, skráaaðgerð.

## Hvar hlutirnir eru

| Slóð | Hvað |
|---|---|
| `navigator/__main__.py` | `main()`, skipanalínan og [`Navigator`](../../reference/navigator/__main__.md#navigator), forritið |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell), rótarviðmótshlutinn: skipanagluggi, skjáborð, valmyndastika, skipanalína, lyklastika |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), glugginn með spjöldunum tveimur, skipt í íblöndunarklasa eftir eiginleikum |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel), einn skráalisti |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | skipanirnar, flokkaðar með viðmótshlutunum sem meðhöndla þær |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md), allir hlutar `navigator.ini` |
| `navigator/lib/` | líkönin: drif, skráaaðgerðir, skoðari, ritill, uppsetning |
| `navigator/models/` | töflur gagnagrunnsins, eitt líkanskjal fyrir hverja |

**Flyttu aldrei inn viðmótshluta úr `navigator.__main__`.** Sú eining er þegar hlaðin sem `__main__`, og ef hún er
flutt inn með nafni verður til annað eintak af hverjum klasa. Flyttu hvern viðmótshluta inn úr hans eigin einingu:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## Ræsing

`main()` gerir allt sem snertir diskinn, í þessari röð, smíðar síðan forritið og keyrir það:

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

`Navigator.__init__` snertir ekki diskinn, og þess vegna getur prófun smíðað það beint. Það býr til `Shell`, sem býr
til valmyndastikuna, skjáborðið og fyrsta `Manager`. [`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start)
endurheimtir síðan vistað skjáborð, ræsir tímamælana og ræsir viðbæturnar síðast, án þess að bíða eftir þeim.

Frá forritinu eru helstu hlutirnir í eins eiginleika fjarlægð:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## Spjöld

Spjald sýnir eina möppu. Staðsetning þess er [`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation),
`Location`, sem virkar fyrir hvaða drif sem er; `Panel.path` er það sama sem staðbundin `Path` og kastar villu á
hverju öðru drifi.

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

Listinn er lesinn á þræði. Kóði sem færir spjald og les síðan `items` verður að bíða eftir lestrinum (í prófunum,
[`LISTED`](16-testing.md#að-bíða-eftir-vinnu-á-þræði)).

## Skipanir

Skipun er lítill klasi, undirklasi `Event`, nefndur eftir `cm*`-skipun DN þar sem hún var til. Hún ber engan kóða;
meðhöndlarinn er `on_*`-aðferð nefnd eftir henni í snake case, á viðmótshlutanum sem svarar henni.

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

Lykill, valmyndaratriði, lyklastikan og skipanaspjaldið (command palette) senda öll skipunina frá viðmótshlutanum sem
hefur fókus; næsti viðmótshluti með meðhöndlara keyrir hana. Skipun sem enginn meðhöndlar er grá. Sjá
[Atburðir, skipanir og lyklar](05-events-commands-keys.md) um hvernig þetta virkar.

## Skipun bætt við, frá upphafi til enda

Dæmið bætir *Spjald > Stærð vals* á Alt+Z við skráastjórann.

**1. Skipunin**, í `navigator/widgets/manager/commands.py` (og `__all__` hennar):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. Meðhöndlarinn.** Aðferð í íblöndunarklasa ræsir verkið og skilar strax; meðhöndlari bíður aldrei eftir
svarglugga.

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

Einnar línu skipun getur í staðinn farið í hlutann `commands:` í ívafinu, eins og flestar í `manager.nml`:
`ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. Hvenær hún má keyra.** `refusal()` skilar ástæðunni fyrir því að hún má það ekki, eða `""`; valmyndaratriði
sýnir ástæðuna sem vísbendingu (tooltip).

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. Lykillinn og valmyndaratriðið**, í `manager.nml`: lína í `keys:` og færsla í valmyndinni Spjald.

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

Atriðið sýnir lykilinn sem taflan bindur; `key='Alt-Z'` er aðeins fyrir skipun sem engin tafla bindur. Skipun fyrir
allt forritið fer í staðinn í `Navigator.keys` og `main_menu.nml`.

**5. Endurmyndaðu og athugaðu:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

Lína skipunarinnar í `keybindings.ini` er nafn klasans hennar í snake case, svo ef klasinn er endurnefndur er
flýtilykill notandans endurnefndur líka.

## Stillingar

Hver stilling er svið í [`Section`](../../reference/navigator/settings.md#section) á sameiginlega `SETTINGS`. Gildið
er hvarfgjarnt: kóði sem les það í áhrifafalli eða bindingu fylgir breytingu.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

Í ívafi skaltu binda við það: `visible: SETTINGS.editor.show_options`.

**Að bæta einni við** þýðir [`Setting`](../../reference/navigator/settings.md#setting) í hlutanum, ásamt kóðanum sem
les hana. Tag sjálfgefna gildisins ræður því hvernig texti skrárinnar er þáttaður; `doc` er athugasemdin í skránni
og vísbendingin á uppsetningarsíðunni.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

Gátreitur þarf þá nafn sitt aftast í hópnýgildi síðunnar (`BEHAVIOR`, `DISPLAY`) og texta aftast í `items` viðkomandi
`CheckBoxes` í `.nml`-skrá uppsetningarsíðunnar. Nýjum hluta er líka bætt við `SECTIONS` og hann tilgreindur sem
tagskýring (annotation) á `Settings`.

Breyting og vistun, eins og hnappurinn *OK* í uppsetningarglugga gerir:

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

`save(section=...)` les skrána aftur og skiptir aðeins út þeim hluta, svo handgerðar breytingar annars staðar haldast.
Úr glugga sem vistar oft skaltu nota `navigator.settings.save_or_say(section, app)`, sem tilkynnir villu einu sinni.

## Drif og `Location`

Skrár geta verið á diskinum, á þjóni, í safnskrá eða í minni. [`Location`](../../reference/navigator/lib/drives/location.md#location)
segir hvar; [drifið](../../reference/navigator/lib/drives/base.md#drive) sem `drive_of()` finnur fyrir hana les og
skrifar þar. Kóði sem á að virka á hvaða drifi sem er tekur við `Location` og kallar aldrei á `open()` eða `os.*` á
hana.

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

Drif lýsir því hvað það getur; spurðu áður en þú býður upp á skipun:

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

## Að framkvæma skráaaðgerð

Tvær reglur gilda um allt sem breytir skrám:

- **Utan lykkjunnar.** Verkið keyrir á þræði í gegnum [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress),
  sem sýnir framvinduglugga aðeins ef það tekur langan tíma. Þráðurinn og lykkjan deila
  [`Job`](../../reference/navigator/lib/system/job.md#job): venjulegum sviðum og stöðvunarflaggi, aldrei viðmótshluta
  eða hvarfgjarnri stöðu.
- **Í gegnum `file.*`-krókana.** Spurðu `before` (viðbót getur neitað) og láttu `after` vita, annars er farið fram hjá
  verndarviðbót. Krókarnir eru skilgreindir í `navigator/lib/plugins/hooks.py`.

Manager-aðferð, ræst af meðhöndlara, sem styttir völdu skrárnar í núll:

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

Aðgerð sem hefur eigin krók (afritun, eyðing, mkdir, endurnefning...) notar `HOOKS.before(name, **payload)` og
`HOOKS.fire(name, **payload)` beint, eins og F7 gerir:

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

Vinnsluþráður sem þarf að spyrja úr þræðinum sínum notar `navigator.lib.plugins.hooks.asker(job, origin)`, sem ber
spurninguna til lykkjunnar í gegnum verkið (job). Langvinn afritunar- og eyðingarverk eru ítarlegri dæmi:
`navigator/lib/file_ops/filecopy.py` og `fileerase.py`.

## Líkön og gagnagrunnurinn

Töflur Navigator eru líkanskjöl undir `navigator/models/`, ein mappa fyrir hvert, smíðuð eins og hver annar íhlutur:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

Notaðu þau í gegnum klasann; gagnagrunnurinn er opnaður í `main()`, og hver prófun fær tóman `:memory:`-gagnagrunn.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

Fyrirspurnir eru fljótlegar en eru samt diskaðgangur: úr meðhöndlara skaltu hafa þær fáar, og vinna magnvinnu á
þræði. [Gagnagrunnurinn](12-database.md) fjallar um líkön, fyrirspurnir og flutning (migration).
