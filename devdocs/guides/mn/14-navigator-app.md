<!-- source: c908dedc028d -->
# Navigator-ийн дотор

Файлын менежер бол үндсэн виджет нь navml компонент байдаг navkit програм юм. Энэ хуудас юу хаана байгааг зааж,
хамгийн их хийгддэг өөрчлөлтүүд болох тушаал, тохиргоо, файлын үйлдэл нэмэхийг алхам алхмаар тайлбарлана.

## Юу хаана байдаг

| Зам | Юу |
|---|---|
| `navigator/__main__.py` | `main()`, тушаалын мөрийн аргументууд, програм болох [`Navigator`](../../reference/navigator/__main__.md#navigator) |
| `navigator/widgets/shell/shell/` | үндсэн виджет [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell): консол, ажлын талбар, цэсийн мөр, тушаалын мөр, товчны мөр |
| `navigator/widgets/manager/manager/` | хоёр самбартай цонх [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), боломж бүрээр миксинүүдэд хуваагдсан |
| `navigator/widgets/manager/panel/` | нэг файлын жагсаалт болох [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel) |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | тушаалууд, тэдгээрийг боловсруулдаг виджетүүдийн хамт бүлэглэсэн |
| `navigator/settings.py` | `navigator.ini`-ийн бүх хэсэг болох [`SETTINGS`](../../reference/navigator/settings.md) |
| `navigator/lib/` | загварууд: дискүүд, файлын үйлдлүүд, харагч, засварлагч, тохиргоо |
| `navigator/models/` | өгөгдлийн сангийн хүснэгтүүд, тус бүр нэг загварын баримт бичиг |

**Виджетийг хэзээ ч `navigator.__main__`-ээс бүү импортло.** Тэр модуль аль хэдийн `__main__` нэрээр ачаалагдсан
тул түүнийг нэрээр нь импортлох нь бүх классын хоёр дахь хуулбарыг үүсгэнэ. Виджет бүрийг өөрийнх нь модулиас
импортлоно:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## Эхлэл

`main()` дискэнд хүрдэг бүх зүйлийг дараах дарааллаар хийгээд, дараа нь програмыг үүсгэж ажиллуулна:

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

`Navigator.__init__` дискэнд огт хүрдэггүй, тиймээс тест түүнийг шууд үүсгэж чадна. Энэ нь `Shell`-ийг үүсгэх ба
`Shell` нь цэсийн мөр, ажлын талбар, анхны `Manager`-ийг үүсгэнэ.
[`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start) дараа нь хадгалсан ажлын талбарыг
сэргээж, таймеруудыг эхлүүлж, хамгийн сүүлд плагинуудыг тэднийг хүлээлгүйгээр эхлүүлнэ.

Програмаас гол объектууд нэг атрибутын зайтай:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## Самбарууд

Самбар нэг хавтсыг харуулна. Түүний байршил нь [`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation)
бөгөөд аль ч диск дээр ажилладаг `Location` юм; `Panel.path` нь үүнтэй ижил боловч локал `Path` бөгөөд бусад диск
дээр онцгой тохиолдол (exception) үүсгэнэ.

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

Жагсаалтыг урсгал (thread) дээр уншина. Самбарыг шилжүүлээд `items`-ийг уншдаг код уншилтыг хүлээх ёстой
(тестэд [`LISTED`](16-testing.md#урсгал-дээрх-ажлыг-хүлээх)).

## Тушаалууд

Тушаал бол жижиг класс, `Event`-ийн дэд класс бөгөөд DN-д `cm*` тушаал байсан бол түүний нэрээр нэрлэгдэнэ. Код
агуулахгүй; боловсруулагч нь түүнд хариулдаг виджет дээрх, түүний нэрийг snake case болгосон `on_*` метод юм.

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

Товч, цэсийн зүйл, товчны мөр, тушаалын палитр бүгд тушаалыг фокустай виджетээс илгээнэ; боловсруулагчтай хамгийн
ойрын виджет түүнийг гүйцэтгэнэ. Хэн ч боловсруулдаггүй тушаал саарал болно. Механизмыг
[Үйл явдал, тушаал ба товч](05-events-commands-keys.md) хуудаснаас үзнэ үү.

## Тушаал нэмэх, эхнээс нь дуустал

Жишээ нь файлын менежерт Alt+Z дээр *Самбар > Сонголтын хэмжээ*-г нэмнэ.

**1. Тушаал**, `navigator/widgets/manager/commands.py`-д (мөн түүний `__all__`-д):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. Боловсруулагч.** Миксиний метод ажлыг эхлүүлээд шууд буцна; боловсруулагч хэзээ ч харилцах цонхыг await
хийдэггүй.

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

Нэг мөрт кодыг оронд нь тэмдэглэгээний `commands:` хэсэгт бичиж болно, `manager.nml`-ийн ихэнх нь тийм:
`ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. Хэзээ ажиллаж болох.** `refusal()` яагаад болохгүйг, эсвэл `""` буцаана; цэсийн зүйл шалтгааныг зөвлөмж
(tooltip) болгон харуулна.

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. Товч ба цэсийн зүйл**, `manager.nml`-д: `keys:` дотор нэг мөр, *Самбар* цэсэнд нэг зүйл.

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

Цэсийн зүйл товчны хүснэгтийн холбосон товчийг харуулна; `key='Alt-Z'` нь ямар ч хүснэгт холбоогүй тушаалд
зориулагдсан. Бүх програмд хамаарах тушаал оронд нь `Navigator.keys` болон `main_menu.nml`-д орно.

**5. Дахин үүсгэж шалгах:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

`keybindings.ini` дахь тушаалын мөр нь түүний классын нэрийг snake case болгосон хэлбэр тул классын нэрийг солих нь
хэрэглэгчийн товчны холболтын нэрийг солино.

## Тохиргоо

Тохиргоо бүр нь хуваалцсан `SETTINGS` дээрх [`Section`](../../reference/navigator/settings.md#section)-ий талбар юм.
Утга нь реактив: түүнийг эффект эсвэл холболтод уншдаг код өөрчлөлтийг дагана.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

Тэмдэглэгээнд түүнд холбоно: `visible: SETTINGS.editor.show_options`.

**Шинээр нэмэх** гэдэг нь хэсэг дээр [`Setting`](../../reference/navigator/settings.md#setting) болон түүнийг
уншдаг код нэмэхийг хэлнэ. Анхдагч утгын төрөл файлын текстийг хэрхэн задлахыг тодорхойлно; `doc` нь файл дахь
тайлбар ба тохиргооны хуудсан дээрх зөвлөмж болно.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

Сонгох нүдэнд дараа нь хуудасны бүлгийн tuple-ийн (`BEHAVIOR`, `DISPLAY`) төгсгөлд нэр нь, тохиргооны хуудасны
`.nml` дахь тэр `CheckBoxes`-ийн `items`-ийн төгсгөлд бичвэр нь хэрэгтэй. Шинэ хэсгийг мөн `SECTIONS`-д нэмж,
`Settings` дээр тайлбарлана (annotation).

Тохиргооны харилцах цонхны OK хийдгийн адил өөрчилж хадгалах нь:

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

`save(section=...)` файлыг дахин уншиж, зөвхөн тэр хэсгийг орлуулдаг тул бусад газар гараар хийсэн засвар
хадгалагдана. Байнга хадгалдаг цонхноос `navigator.settings.save_or_say(section, app)`-ийг ашиглана, энэ нь алдааг
нэг удаа мэдээлнэ.

## Дискүүд ба `Location`

Файлууд дискэн дээр, сервер дээр, архив дотор эсвэл санах ойд байж болно.
[`Location`](../../reference/navigator/lib/drives/location.md#location) хаана гэдгийг хэлнэ; `drive_of()`-ийн түүнд
олдог [диск](../../reference/navigator/lib/drives/base.md#drive) тэнд уншиж, бичнэ. Аль ч диск дээр ажиллах ёстой
код `Location` авах бөгөөд түүн дээр хэзээ ч `open()` эсвэл `os.*` дууддаггүй.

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

Диск юу хийж чадахаа зарладаг; тушаал санал болгохоосоо өмнө асуу:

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

## Файлын үйлдэл хийх

Файлыг өөрчилдөг бүх зүйлд хоёр дүрэм үйлчилнэ:

- **Давталтаас гадуур.** Ажил [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress)-ээр
  урсгал дээр ажиллах бөгөөд удаан үргэлжилбэл л явцын цонх харуулна. Урсгал ба давталт
  [`Job`](../../reference/navigator/lib/system/job.md#job)-ийг хуваалцана: энгийн талбарууд ба зогсоох туг, хэзээ ч
  виджет эсвэл реактив төлөв биш.
- **`file.*` хукуудаар дамжин.** `before`-оос асууж (плагин татгалзаж болно), `after`-т мэдэгдэнэ, эс бөгөөс
  хамгаалалтын плагиныг тойрч гарна. Хукууд `navigator/lib/plugins/hooks.py`-д зарлагдсан.

Боловсруулагчийн эхлүүлсэн, сонгосон файлуудыг тэглэж таслах `Manager`-ийн метод:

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

Өөрийн хуктай үйлдэл (хуулах, устгах, mkdir, нэр солих...) F7-ийн адил `HOOKS.before(name, **payload)` болон
`HOOKS.fire(name, **payload)`-ийг шууд ашиглана:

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

Урсгалаасаа асуулт тавих шаардлагатай ажилчин `navigator.lib.plugins.hooks.asker(job, origin)`-ийг ашиглана, энэ
нь асуултыг job-оор дамжуулан давталтад тавина. Илүү бүрэн жишээ нь удаан ажилладаг хуулах, устгах ажлууд:
`navigator/lib/file_ops/filecopy.py` ба `fileerase.py`.

## Загварууд ба өгөгдлийн сан

Navigator-ийн хүснэгтүүд нь `navigator/models/` доорх загварын баримт бичгүүд, тус бүр нэг хавтас, бусад
компонентын адил бүтээгдэнэ:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

Тэдгээрийг классаар нь дамжуулан ашиглана; өгөгдлийн сан `main()`-д нээгддэг бөгөөд тест бүр хоосон `:memory:`
сан авна.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

Асуулгууд хурдан боловч дискэнд хандсаар байна: боловсруулагчаас цөөн байлгаж, их хэмжээний ажлыг урсгал дээр хийнэ.
[Өгөгдлийн сан](12-database.md) хуудас загвар, асуулга, шилжүүлэлтийг тайлбарлана.
