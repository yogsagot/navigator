<!-- source: c908dedc028d -->
# Navigator ichidan

Fayl menejeri navkit ilovasi boʻlib, uning ildiz vidjeti navml komponentidir. Bu sahifa nima qayerda joylashganini
koʻrsatadi va eng koʻp kiritiladigan oʻzgarishlarni bosqichma-bosqich koʻrib chiqadi: buyruq, sozlama, fayl amali.

## Nima qayerda

| Yoʻl | Nima |
|---|---|
| `navigator/__main__.py` | `main()`, buyruq satri argumentlari va [`Navigator`](../../reference/navigator/__main__.md#navigator), ilovaning oʻzi |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell), ildiz vidjet: konsol, ish stoli, menyu satri, buyruq satri, tugmalar satri |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), ikki panelli oyna, imkoniyatlar boʻyicha mixinlarga boʻlingan |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel), bitta fayllar roʻyxati |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | buyruqlar, ularni bajaradigan vidjetlar bilan birga guruhlangan |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md), `navigator.ini` ning har bir boʻlimi |
| `navigator/lib/` | modellar: disklar, fayl amallari, koʻruvchi, muharrir, konfiguratsiya |
| `navigator/models/` | maʼlumotlar bazasi jadvallari, har biri bitta model hujjati |

**Vidjetni hech qachon `navigator.__main__` dan import qilmang.** Bu modul allaqachon `__main__` sifatida
yuklangan, uni nomi bilan import qilish esa har bir sinfning ikkinchi nusxasini yaratadi. Har bir vidjetni oʻz
modulidan import qiling:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## Ishga tushish

`main()` diskka tegadigan hamma narsani shu tartibda bajaradi, keyin ilovani quradi va ishga tushiradi:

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

`Navigator.__init__` diskka tegmaydi, shuning uchun test uni toʻgʻridan-toʻgʻri qurishi mumkin. U `Shell` ni
yaratadi, `Shell` esa menyu satrini, ish stolini va birinchi `Manager` ni yaratadi.
[`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start) keyin saqlangan ish stolini
tiklaydi, taymerlarni ishga tushiradi va eng oxirida plaginlarni ularni kutmasdan ishga tushiradi.

Ilovadan asosiy obyektlar bitta atribut narida:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## Panellar

Panel bitta jildni koʻrsatadi. Uning joyi
[`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation), yaʼni `Location` boʻlib,
u har qanday diskda ishlaydi; `Panel.path` mahalliy `Path` sifatida xuddi shu narsa boʻlib, boshqa har qanday diskda
istisno chiqaradi.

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

Roʻyxat oqimda oʻqiladi. Panelni boshqa joyga oʻtkazib, keyin `items` ni oʻqiydigan kod oʻqish tugashini kutishi kerak
(testlarda [`LISTED`](16-testing.md#oqimdagi-ishni-kutish)).

## Buyruqlar

Buyruq kichik sinf, `Event` ning quyi sinfi boʻlib, DN da `cm*` buyrugʻi boʻlgan boʻlsa, uning nomi bilan ataladi. U
hech qanday kod saqlamaydi; ishlovchi bu nomdan snake case koʻrinishida yasalgan `on_*` metodi boʻlib, unga javob
beradigan vidjetda turadi.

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

Tugma, menyu bandi, tugmalar satri va buyruqlar palitrasi buyruqni fokusdagi vidjetdan yuboradi; ishlovchisi bor eng
yaqin vidjet uni bajaradi. Hech kim bajarmaydigan buyruq kulrang koʻrinadi. Mexanizm haqida
[Hodisalar, buyruqlar va tugmalar](05-events-commands-keys.md) ga qarang.

## Buyruqni boshidan oxirigacha qoʻshish

Misol fayl menejeriga `Alt+Z` dagi *Panel > Tanlov hajmi* ni qoʻshadi.

**1. Buyruq**, `navigator/widgets/manager/commands.py` da (va uning `__all__` ida):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. Ishlovchi.** Mixin metodi ishni boshlaydi va darhol qaytadi; ishlovchi hech qachon muloqot oynasini kutmaydi
(await qilmaydi).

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

Bir qatorli kod buning oʻrniga belgilashning `commands:` boʻlimiga yozilishi mumkin, `manager.nml` dagilarning
koʻpchiligi shunday: `ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. Qachon bajarilishi mumkin.** `refusal()` nima uchun mumkin emasligini yoki `""` ni qaytaradi; menyu bandi
sababni maslahat sifatida koʻrsatadi.

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. Tugma va menyu bandi**, `manager.nml` da: `keys:` dagi bitta satr va *Panel* menyusidagi bitta band.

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

Band jadval biriktirgan tugmani koʻrsatadi; `key='Alt-Z'` faqat hech qaysi jadval biriktirmagan buyruq uchun. Butun
ilova uchun buyruq esa `Navigator.keys` va `main_menu.nml` ga yoziladi.

**5. Qayta generatsiya qilish va tekshirish:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

Buyruqning `keybindings.ini` dagi satri uning snake case koʻrinishidagi sinf nomidir, shuning uchun sinfni qayta
nomlash foydalanuvchining tugma biriktirishini ham qayta nomlaydi.

## Sozlamalar

Har bir sozlama umumiy `SETTINGS` dagi [`Section`](../../reference/navigator/settings.md#section) ning maydonidir.
Qiymat reaktiv: uni effektda yoki bogʻlashda oʻqiydigan kod oʻzgarishga ergashadi.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

Belgilashda unga bogʻlang: `visible: SETTINGS.editor.show_options`.

**Sozlama qoʻshish** boʻlimga [`Setting`](../../reference/navigator/settings.md#setting) va uni oʻqiydigan kodni
qoʻshishni anglatadi. Faylning matni qanday tahlil qilinishini standart qiymatning turi belgilaydi; `doc` fayldagi
izoh va sozlamalar sahifasidagi maslahatdir.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

Shundan keyin bayroqchaga sahifa guruhi kortejining (`BEHAVIOR`, `DISPLAY`) oxirida uning nomi va sozlamalar
sahifasining `.nml` faylida oʻsha `CheckBoxes` ning `items` oxirida yozuv kerak boʻladi. Yangi boʻlim `SECTIONS` ga
ham qoʻshiladi va `Settings` da annotatsiya qilinadi.

Sozlamalar muloqot oynasining *OK* tugmasi qilganidek oʻzgartirish va saqlash:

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

`save(section=...)` faylni qayta oʻqiydi va faqat oʻsha boʻlimni almashtiradi, shuning uchun boshqa joylardagi qoʻlda
kiritilgan tuzatishlar saqlanib qoladi. Tez-tez saqlaydigan oynadan `navigator.settings.save_or_say(section, app)` ni
ishlating, u nosozlik haqida bir marta xabar beradi.

## Disklar va `Location`

Fayllar diskda, serverda, arxivda yoki xotirada boʻlishi mumkin.
[`Location`](../../reference/navigator/lib/drives/location.md#location) ularning qayerdaligini aytadi; `drive_of()`
u uchun topadigan [disk](../../reference/navigator/lib/drives/base.md#drive) oʻsha yerda oʻqiydi va yozadi. Har qanday
diskda ishlashi kerak boʻlgan kod `Location` ni oladi va unga hech qachon `open()` yoki `os.*` ni chaqirmaydi.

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

Disk nimalarni qila olishini eʼlon qiladi; buyruqni taklif qilishdan oldin soʻrang:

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

## Fayl amalini bajarish

Fayllarni oʻzgartiradigan har qanday narsa uchun ikkita qoida amal qiladi:

- **Sikldan tashqarida.** Ish
  [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress) orqali oqimda bajariladi,
  u jarayon oynasini faqat ish choʻzilsagina koʻrsatadi. Oqim va sikl
  [`Job`](../../reference/navigator/lib/system/job.md#job) ni baham koʻradi: oddiy maydonlar va toʻxtatish bayrogʻi,
  hech qachon vidjet yoki reaktiv holat emas.
- **`file.*` hooklari orqali.** `before` dan soʻrang (plagin rad etishi mumkin) va `after` ga xabar bering, aks holda
  himoya plagini chetlab oʻtiladi. Hooklar `navigator/lib/plugins/hooks.py` da eʼlon qilingan.

Ishlovchi ishga tushiradigan, tanlangan fayllarni qisqartiradigan (truncate) `Manager` metodi:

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

Oʻz hookiga ega amal (nusxalash, oʻchirish, jild yaratish, qayta nomlash...) `F7` qilganidek
`HOOKS.before(name, **payload)` va `HOOKS.fire(name, **payload)` ni toʻgʻridan-toʻgʻri ishlatadi:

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

Oʻz oqimidan savol berishi kerak boʻlgan ishchi `navigator.lib.plugins.hooks.asker(job, origin)` dan foydalanadi, u
savolni job orqali siklga uzatadi. Uzoq davom etadigan nusxalash va oʻchirish ishlari toʻliqroq misollardir:
`navigator/lib/file_ops/filecopy.py` va `fileerase.py`.

## Modellar va maʼlumotlar bazasi

Navigatorning jadvallari `navigator/models/` ostidagi model hujjatlari boʻlib, har biri alohida jildda va har qanday
komponent kabi quriladi:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

Ulardan sinf orqali foydalaning; maʼlumotlar bazasi `main()` da ochiladi, har bir test esa boʻsh `:memory:` bazasini
oladi.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

Soʻrovlar tez, lekin baribir diskka murojaat: ishlovchidan ularni kam qiling, katta ishni esa oqimda bajaring.
[Maʼlumotlar bazasi](12-database.md) modellar, soʻrovlar va migratsiyani yoritadi.
