<!-- source: c908dedc028d -->
# Navigator-yň içi

Faýl dolandyryjysy kök widjeti navml komponenti bolan navkit programmasydyr. Bu sahypa nämäniň nirededigini görkezýär we iň köp edilýän üýtgeşmeleri ädimme-ädim düşündirýär: buýruk, sazlama, faýl amaly.

## Nämäniň nirededigi

| Ýol | Näme |
|---|---|
| `navigator/__main__.py` | `main()`, buýruk setiri we [`Navigator`](../../reference/navigator/__main__.md#navigator), programmanyň özi |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell), kök widjet: konsol, iş stoly, menýu zolagy, buýruk setiri, düwme zolagy |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), iki panelli penjire, mümkinçilikler boýunça garyndylara bölünen |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel), bir faýl sanawy |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | buýruklar, olary işleýän widjetler bilen toparlanan |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md), `navigator.ini` faýlynyň ähli bölümleri |
| `navigator/lib/` | modeller: diskler, faýl amallary, görüji, redaktor, konfigurasiýa |
| `navigator/models/` | maglumat bazasynyň tablisalary, her biri bir model resminamasy |

**Widjeti hiç haçan `navigator.__main__`-dan import etmäň.** Ol modul eýýäm `__main__` hökmünde ýüklenen, ony ady bilen import etmek bolsa her klasyň ikinji nusgasyny döredýär. Her widjeti öz modulyndan import ediň:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## Başlangyç

`main()` diske degýän ähli zady şu tertipde edýär, soňra programmany gurýar we işledýär:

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

`Navigator.__init__` diske degmeýär, şonuň üçin test ony gönüden-göni gurup bilýär. Ol `Shell`-i döredýär, `Shell` bolsa menýu zolagyny, iş stoluny we birinji `Manager`-i döredýär. Soňra [`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start) ýazdyrylan iş stoluny dikeldýär, taýmerleri işledýär we iň soňunda plaginleri olara garaşman işe girizýär.

Programmadan esasy obýektler bir atribut uzaklykda:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## Paneller

Panel bir bukjany görkezýär. Onuň ýeri [`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation), islendik diskde işleýän `Location`; `Panel.path` lokal `Path` görnüşinde şol bir zat, başga islendik diskde bolsa kadadan çykma döredýär.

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

Sanaw akymda okalýar. Paneli süýşürip, soň `items`-i okaýan kod okalmagyna garaşmaly (testlerde [`LISTED`](16-testing.md#akymdaky-işe-garaşmak)).

## Buýruklar

Buýruk kiçijik klas, `Event`-iň kiçi klasy bolup, bar bolan ýerinde DN-iň `cm*` buýrugynyň adyny göterýär. Onda kod ýok; işleýji oňa jogap berýän widjetdäki, onuň adyny snake case görnüşinde göterýän `on_*` metodydyr.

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

Düwme, menýu elementi, düwme zolagy we buýruklar paleti buýrugy fokusdaky widjetden iberýär; işleýjisi bolan iň ýakyn widjet ony ýerine ýetirýär. Hiç kimiň işlemeýän buýrugy çal reňkde görkezilýär. Mehanizm üçin [Wakalar, buýruklar we düwmeler](05-events-commands-keys.md) sahypasyna serediň.

## Buýrugy başdan ahyryna goşmak

Mysal faýl dolandyryjysyna Alt+Z düwmesinde *Panel > Saýlawyň ölçegi* goşýar.

**1. Buýruk**, `navigator/widgets/manager/commands.py` içinde (we onuň `__all__`-ynda):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. Işleýji.** Garyndy metody işi başladýar we derrew yzyna gaýdýar; işleýji hiç haçan dialog penjiresine garaşmaýar.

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

Bir setirlik kod onuň ýerine belgilemäniň `commands:` bölümine hem girip biler, `manager.nml`-iň köpüsiniňki ýaly: `ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. Haçan işläp biljekdigi.** `refusal()` näme üçin işläp bilmejekdigini ýa-da `""` gaýtarýar; menýu elementi sebäbi öz gysga düşündirişi hökmünde görkezýär.

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. Düwme we menýu elementi**, `manager.nml` içinde: `keys:` içinde bir setir we Panel menýusynda bir element.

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

Element tablisanyň baglaýan düwmesini görkezýär; `key='Alt-Z'` diňe hiç bir tablisanyň baglamaýan buýrugy üçin. Bütin programma üçin buýruk onuň ýerine `Navigator.keys` we `main_menu.nml` içine girýär.

**5. Täzeden döretmek we barlamak:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

Buýrugyň `keybindings.ini` içindäki setiri onuň snake case görnüşindäki klas adydyr, şonuň üçin klasyň adyny üýtgetmek ulanyjynyň baglamasynyň hem adyny üýtgedýär.

## Sazlamalar

Her sazlama umumy `SETTINGS`-däki [`Section`](../../reference/navigator/settings.md#section)-yň meýdanydyr. Baha reaktiwdir: ony effektde ýa-da baglamada okaýan kod üýtgeşmä eýerýär.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

Belgilemede oňa baglaň: `visible: SETTINGS.editor.show_options`.

**Täzesini goşmak** bölümde [`Setting`](../../reference/navigator/settings.md#setting) we ony okaýan kody aňladýar. Adaty bahanyň görnüşi faýldaky tekstiň nähili derňeljekdigini kesgitleýär; `doc` faýldaky teswir we sazlama sahypasyndaky gysga düşündiriş.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

Soňra belgi gutusyna sahypanyň topar kortežiniň (`BEHAVIOR`, `DISPLAY`) ahyrynda ady we sazlama sahypasynyň `.nml` faýlyndaky şol `CheckBoxes`-iň `items` sanawynyň ahyrynda ýazgy gerek. Täze bölüm hem `SECTIONS`-e goşulýar we `Settings`-de annotirlenýär.

Sazlama dialog penjiresiniň OK düwmesiniň edişi ýaly üýtgetmek we ýazdyrmak:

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

`save(section=...)` faýly täzeden okaýar we diňe şol bölümi çalyşýar, şonuň üçin başga ýerdäki el bilen edilen üýtgeşmeler saklanýar. Köp ýazdyrýan penjireden `navigator.settings.save_or_say(section, app)` ulanyň, ol şowsuzlyk barada bir gezek habar berýär.

## Diskler we `Location`

Faýllar diskde, serwerde, arhiwde ýa-da ýatda bolup biler. [`Location`](../../reference/navigator/lib/drives/location.md#location) niredediklerini aýdýar; `drive_of()` funksiýasynyň ol üçin tapýan [diski](../../reference/navigator/lib/drives/base.md#drive) şol ýerde okaýar we ýazýar. Islendik diskde işlemeli kod `Location` alýar we onuň üçin hiç haçan `open()` ýa-da `os.*` çagyrmaýar.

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

Disk näme edip bilýändigini yglan edýär; buýrugy hödürlemezden öň soraň:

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

## Faýl amalyny ýerine ýetirmek

Faýllary üýtgedýän islendik zat üçin iki düzgün bar:

- **Siklden daşarda.** Iş [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress) arkaly akymda işleýär, ol diňe iş uzaga çekse ösüş penjiresini görkezýär. Akym we sikl [`Job`](../../reference/navigator/lib/system/job.md#job) obýektini paýlaşýar: ýönekeý meýdanlar we duruzma baýdagy, hiç haçan widjet ýa-da reaktiw ýagdaý däl.
- **`file.*` ilgekleri arkaly.** `before` soraň (plagin ret edip biler) we `after` habar beriň, ýogsa goragçy plagin aýlanyp geçilýär. Ilgekler `navigator/lib/plugins/hooks.py` içinde yglan edilen.

Işleýjiniň işe girizýän, saýlanan faýllary kesip boşadýan `Manager` metody:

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

Öz ilgegi bolan amal (göçürmek, pozmak, mkdir, adyny üýtgetmek...) `F7`-niň edişi ýaly `HOOKS.before(name, **payload)` we `HOOKS.fire(name, **payload)` gönüden-göni ulanýar:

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

Öz akymyndan sorag bermeli işçi `navigator.lib.plugins.hooks.asker(job, origin)` ulanýar, ol soragy iş arkaly sikle ýetirýär. Uzak dowam edýän göçürmek we pozmak işleri has doly mysallardyr: `navigator/lib/file_ops/filecopy.py` we `fileerase.py`.

## Modeller we maglumat bazasy

Navigator-yň tablisalary `navigator/models/` astyndaky model resminamalarydyr, her biri bir bukjada, islendik komponent ýaly gurlan:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

Olary klas arkaly ulanyň; maglumat bazasy `main()` içinde açylýar, her test bolsa boş `:memory:` bazasyny alýar.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

Soraglar çalt, ýöne şonda-da diske ýüzlenmedir: işleýjiden olary az saklaň, köpçülikleýin işi bolsa akymda ediň. [Maglumat bazasy](12-database.md) modelleri, soraglary we migrasiýany düşündirýär.
