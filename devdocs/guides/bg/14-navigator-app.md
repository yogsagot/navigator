<!-- source: c908dedc028d -->
# Как е устроен Navigator

Файловият мениджър е приложение на navkit, чийто корен уиджет е компонент на navml. Тази страница показва къде какво
се намира и разглежда най-честите промени: команда, настройка, файлова операция.

## Къде какво се намира

| Път | Какво |
|---|---|
| `navigator/__main__.py` | `main()`, командният ред и [`Navigator`](../../reference/navigator/__main__.md#navigator), приложението |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell), корен уиджетът: конзола, работен плот, лента с менюта, команден ред, ред с клавиши |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), двупанелният прозорец, разделен на миксини (mixin) по функции |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel), един списък с файлове |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | командите, групирани с уиджетите, които ги обработват |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md), всички раздели на `navigator.ini` |
| `navigator/lib/` | моделите: устройства, файлови операции, преглед, редактор, конфигурация |
| `navigator/models/` | таблиците на базата данни, по един документ с модел за всяка |

**Никога не импортирайте уиджет от `navigator.__main__`.** Този модул вече е зареден като `__main__` и импортирането
му по име създава второ копие на всеки клас. Импортирайте всеки уиджет от собствения му модул:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## Стартиране

`main()` прави всичко, което докосва диска, в този ред, след това създава приложението и го стартира:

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

`Navigator.__init__` не докосва диска, затова тестът може да създаде приложението директно. То създава `Shell`, който
създава лентата с менюта, работния плот и първия `Manager`. След това
[`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start) възстановява запазен работен плот,
пуска таймерите и накрая стартира плъгините, без да ги чака.

От приложението основните обекти са на един атрибут разстояние:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## Панели

Панелът показва една папка. Мястото му е
[`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation), обект `Location`, който
работи за всяко устройство; `Panel.path` е същото като локален `Path` и хвърля изключение на всяко друго устройство.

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

Списъкът се чете в нишка. Код, който премества панел и след това чете `items`, трябва да изчака четенето (в тестовете
— [`LISTED`](16-testing.md#изчакване-на-работа-в-нишка)).

## Команди

Командата е малък клас, подклас на `Event`, наречен на командата `cm*` на DN, където такава е имало. Тя не съдържа
код; обработчикът е метод `on_*`, наречен на нея в snake case, в уиджета, който ѝ отговаря.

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

Клавиш, елемент на менюто, редът с клавиши и палитрата с команди излъчват командата от уиджета на фокус; изпълнява я
най-близкият уиджет с обработчик. Команда, която никой не обработва, е посивена. Механизмът е описан в
[Събития, команди и клавиши](05-events-commands-keys.md).

## Добавяне на команда от начало до край

Примерът добавя *Панел > Размер на избора* на Alt+Z към файловия мениджър.

**1. Командата**, в `navigator/widgets/manager/commands.py` (и в неговия `__all__`):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. Обработчикът.** Метод на миксин започва работата и веднага се връща; обработчикът никога не чака диалогов
прозорец.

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

Кратка команда може вместо това да отиде в раздела `commands:` на маркирането, както повечето в `manager.nml`:
`ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. Кога може да се изпълни.** `refusal()` връща причината, поради която не може, или `""`; елементът на менюто
показва причината като подсказка.

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. Клавишът и елементът на менюто**, в `manager.nml`: ред в `keys:` и елемент в менюто *Панел*.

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

Елементът показва клавиша, с който го обвързва таблицата; `key='Alt-Z'` е само за команда, която никоя таблица не
обвързва. Команда за цялото приложение отива вместо това в `Navigator.keys` и `main_menu.nml`.

**5. Генериране и проверка:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

Редът на командата в `keybindings.ini` е името на класа ѝ в snake case, така че преименуването на класа преименува и
клавишната комбинация на потребителя.

## Настройки

Всяка настройка е поле на [`Section`](../../reference/navigator/settings.md#section) в общия обект `SETTINGS`.
Стойността е реактивна: код, който я чете в ефект или обвързване, следва промяната ѝ.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

В маркирането я обвържете: `visible: SETTINGS.editor.show_options`.

**Добавянето на настройка** означава [`Setting`](../../reference/navigator/settings.md#setting) в раздела, заедно с
кода, който я чете. Типът на стойността по подразбиране определя как се разбира текстът във файла; `doc` е коментарът
във файла и подсказката на страницата с настройки.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

Тогава квадратчето за отметка изисква името си в края на кортежа на групата на страницата (`BEHAVIOR`, `DISPLAY`) и
надпис в края на `items` на онзи `CheckBoxes` в `.nml` на страницата с настройки. Нов раздел се добавя и в `SECTIONS`
и се анотира в `Settings`.

Промяна и запазване, както прави бутонът OK на диалог с настройки:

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

`save(section=...)` прочита файла наново и заменя само този раздел, така че ръчните промени другаде оцеляват. От
прозорец, който запазва често, използвайте `navigator.settings.save_or_say(section, app)`, който съобщава за неуспех
само веднъж.

## Устройства и `Location`

Файловете може да са на диска, на сървър, в архив или в паметта. [`Location`](../../reference/navigator/lib/drives/location.md#location)
казва къде; [устройството](../../reference/navigator/lib/drives/base.md#drive), което `drive_of()` намира за него, чете
и пише там. Код, предназначен да работи на всяко устройство, приема `Location` и никога не извиква `open()` или
`os.*` върху него.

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

Устройството обявява какво може; попитайте го, преди да предложите команда:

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

## Изпълнение на файлова операция

Две правила важат за всичко, което променя файлове:

- **Извън цикъла.** Работата се изпълнява в нишка чрез
  [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress), която показва прозорец
  с напредъка само ако отнеме дълго. Нишката и цикълът споделят
  [`Job`](../../reference/navigator/lib/system/job.md#job): обикновени полета и флаг за спиране, никога уиджет или
  реактивно състояние.
- **През куките `file.*`.** Попитайте `before` (плъгин може да откаже) и съобщете `after`, иначе плъгин-пазач се
  заобикаля. Куките са декларирани в `navigator/lib/plugins/hooks.py`.

Метод на `Manager`, пуснат от обработчик, който съкращава избраните файлове до нулев размер:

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

Операция със собствена кука (копиране, изтриване, mkdir, преименуване...) използва `HOOKS.before(name, **payload)` и
`HOOKS.fire(name, **payload)` директно, както прави F7:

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

Работник, който трябва да попита нещо от своята нишка, използва `navigator.lib.plugins.hooks.asker(job, origin)`,
който предава въпроса на цикъла чрез задачата. По-пълните примери са дълготрайните задачи за копиране и изтриване:
`navigator/lib/file_ops/filecopy.py` и `fileerase.py`.

## Моделите и базата данни

Таблиците на Navigator са документи с модели под `navigator/models/`, всеки в своя папка, изградени като всеки
компонент:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

Използвайте ги чрез класа; базата данни се отваря в `main()`, а всеки тест получава празна база `:memory:`.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

Заявките са бързи, но все пак са достъп до диска: от обработчик ги правете малко, а масовата работа вършете в нишка.
[Базата данни](12-database.md) описва моделите, заявките и миграцията.
