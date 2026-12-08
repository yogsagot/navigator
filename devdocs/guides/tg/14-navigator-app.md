<!-- source: c908dedc028d -->
# Navigator аз дарун

Мудири файлҳо барномаи navkit аст, ки виҷети решагиаш компоненти navml мебошад. Ин саҳифа нишон медиҳад, ки чӣ дар куҷост, ва тағйиротеро, ки аз ҳама бештар ворид карда мешаванд, қадам ба қадам шарҳ медиҳад: фармон, танзим, амали файлӣ.

## Чӣ дар куҷост

| Роҳ | Чӣ |
|---|---|
| `navigator/__main__.py` | `main()`, сатри фармон ва [`Navigator`](../../reference/navigator/__main__.md#navigator), худи барнома |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell), виҷети решагӣ: консол, мизи корӣ, навори меню, сатри фармон, лавҳаи тугмаҳо |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), тирезаи дупанела, ки аз рӯи вазифаҳо ба омехтаҳо (mixins) ҷудо шудааст |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel), як рӯйхати файлҳо |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | фармонҳо, ки бо виҷетҳои коркардкунандаашон гурӯҳбандӣ шудаанд |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md), ҳар бахши `navigator.ini` |
| `navigator/lib/` | моделҳо: дискҳо, амалҳои файлӣ, намоишгар, муҳаррир, конфигуратсия |
| `navigator/models/` | ҷадвалҳои пойгоҳи дода, ҳар кадом як ҳуҷҷати модел |

**Ҳеҷ гоҳ виҷетро аз `navigator.__main__` ворид (import) накунед.** Он модул аллакай ҳамчун `__main__` бор шудааст, ва ворид кардани он бо номаш нусхаи дуюми ҳар синфро месозад. Ҳар виҷетро аз модули худаш ворид кунед:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## Оғоз

`main()` ҳама кореро, ки ба диск даст мерасонад, бо ҳамин тартиб иҷро мекунад, баъд барномаро сохта иҷро мекунад:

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

`Navigator.__init__` ба диск даст намерасонад, бинобар ин санҷиш метавонад онро бевосита созад. Он `Shell`-ро месозад, ки навори меню, мизи корӣ ва `Manager`-и аввалинро месозад. Баъд [`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start) мизи кории нигоҳдоштаро барқарор мекунад, таймерҳоро оғоз мекунад ва дар охир плагинҳоро бе интизор шудан ба онҳо оғоз мекунад.

Аз барнома объектҳои асосӣ дар масофаи як атрибут ҷойгиранд:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## Панелҳо

Панел як ҷузвдонро нишон медиҳад. Ҷои он [`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation) аст, як `Location`, ки барои ҳар диск кор мекунад; `Panel.path` ҳамон ҷо ҳамчун `Path`-и маҳаллӣ аст ва дар ҳар диски дигар истисно мебарорад.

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

Рӯйхат дар ришта хонда мешавад. Коде, ки панелро ба ҷои дигар мебарад ва баъд `items`-ро мехонад, бояд хониданро интизор шавад (дар санҷишҳо [`LISTED`](16-testing.md#интизории-кор-дар-ришта)).

## Фармонҳо

Фармон синфи хурд аст, зерсинфи `Event`, ки дар ҷое, ки дар DN фармони `cm*` буд, ба номи он номгузорӣ шудааст. Он код надорад; коркардкунанда методи `on_*` аст, ки ба номи фармон бо snake case номгузорӣ шудааст ва дар виҷете ҷойгир аст, ки ба он ҷавоб медиҳад.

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

Тугма, банди меню, лавҳаи тугмаҳо ва палитраи фармонҳо ҳама фармонро аз виҷети фокусдор мефиристанд; наздиктарин виҷете, ки коркардкунанда дорад, онро иҷро мекунад. Фармоне, ки ҳеҷ кас коркард намекунад, хира нишон дода мешавад. Механизмро дар [Ҳодисаҳо, фармонҳо ва тугмаҳо](05-events-commands-keys.md) бинед.

## Илова кардани фармон аз аввал то охир

Мисол ба мудири файлҳо *Панел > Андозаи интихоб*-ро бо Alt+Z илова мекунад.

**1. Фармон**, дар `navigator/widgets/manager/commands.py` (ва `__all__`-и он):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. Коркардкунанда.** Методи омехта корро оғоз мекунад ва фавран бармегардад; коркардкунанда ҳеҷ гоҳ равзанаи гуфтугӯро интизор (await) намешавад.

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

Фармони яксатра метавонад ба ҷои ин дар бахши `commands:`-и нишонагузорӣ ҷой гирад, чунон ки аксари фармонҳои `manager.nml` ҳастанд: `ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. Кай метавонад иҷро шавад.** `refusal()` сабаби иҷро нашуданро ё `""`-ро бармегардонад; банди меню сабабро ҳамчун маслиҳати худ нишон медиҳад.

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. Тугма ва банди меню**, дар `manager.nml`: як сатр дар `keys:` ва як банд дар менюи *Панел*.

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

Банд тугмаеро нишон медиҳад, ки ҷадвал мепайвандад; `key='Alt-Z'` танҳо барои фармонест, ки ягон ҷадвал онро намепайвандад. Фармоне, ки ба тамоми барнома тааллуқ дорад, ба ҷои ин ба `Navigator.keys` ва `main_menu.nml` меравад.

**5. Аз нав тавлид кардан ва санҷидан:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

Сатри фармон дар `keybindings.ini` номи синфи он бо snake case аст, бинобар ин иваз кардани номи синф номи пайвасти тугмаҳои корбарро низ иваз мекунад.

## Танзимот

Ҳар танзим майдони [`Section`](../../reference/navigator/settings.md#section) дар `SETTINGS`-и умумӣ аст. Қимат реактивӣ аст: коде, ки онро дар эффект ё пайвастан мехонад, ба тағйир пайравӣ мекунад.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

Дар нишонагузорӣ ба он пайваст кунед: `visible: SETTINGS.editor.show_options`.

**Илова кардани танзим** маънои [`Setting`](../../reference/navigator/settings.md#setting)-ро дар бахш дорад, бо коде, ки онро мехонад. Навъи қимати пешфарз муайян мекунад, ки матни файл чӣ тавр таҳлил карда мешавад; `doc` шарҳ дар файл ва маслиҳат дар саҳифаи танзим аст.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

Баъд қуттии интихоб номашро дар охири кортежи гурӯҳи саҳифа (`BEHAVIOR`, `DISPLAY`) ва сарлавҳаро дар охири `items`-и он `CheckBoxes` дар `.nml`-и саҳифаи танзим талаб мекунад. Бахши нав инчунин ба `SECTIONS` илова мешавад ва дар `Settings` эзоҳи навъ (annotation) мегирад.

Тағйир додан ва нигоҳ доштан, чунон ки *OK*-и равзанаи танзим мекунад:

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

`save(section=...)` файлро аз нав мехонад ва танҳо ҳамон бахшро иваз мекунад, бинобар ин тағйироти дастӣ дар ҷойҳои дигар боқӣ мемонанд. Аз тирезае, ки зуд-зуд нигоҳ медорад, `navigator.settings.save_or_say(section, app)`-ро истифода баред, ки нокомиро як бор хабар медиҳад.

## Дискҳо ва `Location`

Файлҳо метавонанд дар диск, дар сервер, дар бойгонӣ ё дар хотира бошанд. [`Location`](../../reference/navigator/lib/drives/location.md#location) мегӯяд, ки дар куҷо; [диске](../../reference/navigator/lib/drives/base.md#drive), ки `drive_of()` барои он меёбад, дар он ҷо мехонад ва менависад. Коде, ки бояд дар ҳар диск кор кунад, `Location` мегирад ва ҳеҷ гоҳ `open()` ё `os.*`-ро бар он фарохонӣ намекунад.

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

Диск эълон мекунад, ки чӣ карда метавонад; пеш аз пешниҳоди фармон пурсед:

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

## Иҷрои амали файлӣ

Барои ҳар чизе, ки файлҳоро тағйир медиҳад, ду қоида амал мекунад:

- **Берун аз давр.** Кор дар ришта тавассути [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress) иҷро мешавад, ки равзанаи пешравиро танҳо вақте нишон медиҳад, ки кор дароз кашад. Ришта ва давр як [`Job`](../../reference/navigator/lib/system/job.md#job)-ро муштарак истифода мебаранд: майдонҳои оддӣ ва парчами қатъ, ҳеҷ гоҳ виҷет ё ҳолати реактивӣ не.
- **Тавассути хукҳои `file.*`.** `before`-ро пурсед (плагин метавонад рад кунад) ва ба `after` хабар диҳед, вагарна плагини муҳофиз сарфи назар мешавад. Хукҳо дар `navigator/lib/plugins/hooks.py` эълон шудаанд.

Методи `Manager`, ки аз ҷониби коркардкунанда оғоз мешавад ва файлҳои интихобшударо то андозаи сифр кӯтоҳ мекунад:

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

Амале, ки хуки худро дорад (нусхабардорӣ, нест кардан, mkdir, иваз кардани ном...), `HOOKS.before(name, **payload)` ва `HOOKS.fire(name, **payload)`-ро бевосита истифода мебарад, чунон ки F7 мекунад:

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

Коргаре (worker), ки бояд аз риштаи худ савол диҳад, `navigator.lib.plugins.hooks.asker(job, origin)`-ро истифода мебарад, ки саволро тавассути job ба давр мерасонад. Вазифаҳои дарозмуддати нусхабардорӣ ва нест кардан мисолҳои пурратар мебошанд: `navigator/lib/file_ops/filecopy.py` ва `fileerase.py`.

## Моделҳо ва пойгоҳи дода

Ҷадвалҳои Navigator ҳуҷҷатҳои модел дар `navigator/models/` мебошанд, ҳар кадом дар ҷузвдони худ, ки мисли ҳар компонент сохта мешаванд:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

Онҳоро тавассути синф истифода баред; пойгоҳи дода дар `main()` кушода мешавад, ва ҳар санҷиш пойгоҳи холии `:memory:` мегирад.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

Дархостҳо зуданд, вале боз ҳам дастрасӣ ба диск мебошанд: аз коркардкунанда онҳоро кам нигоҳ доред ва кори калонро дар ришта иҷро кунед. [Пойгоҳи дода](12-database.md) моделҳо, дархостҳо ва миграсияро фаро мегирад.
