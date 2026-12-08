<!-- source: c908dedc028d -->
# Усередині Navigator

Файловий менеджер — це застосунок navkit, кореневий віджет якого є компонентом navml. Ця сторінка показує, де що
лежить, і крок за кроком проводить через найчастіші зміни: команду, налаштування, файлову операцію.

## Де що лежить

| Шлях | Що там |
|---|---|
| `navigator/__main__.py` | `main()`, командний рядок і [`Navigator`](../../reference/navigator/__main__.md#navigator), сам застосунок |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell), кореневий віджет: консоль, робочий стіл, рядок меню, командний рядок, рядок клавіш |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), вікно з двома панелями, розділене на домішки за функціями |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel), один список файлів |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | команди, згруповані разом із віджетами, що їх обробляють |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md), усі секції `navigator.ini` |
| `navigator/lib/` | моделі: диски, файлові операції, переглядач, редактор, конфігурація |
| `navigator/models/` | таблиці бази даних, по одному документу моделі на кожну |

**Ніколи не імпортуйте віджет із `navigator.__main__`.** Цей модуль уже завантажено як `__main__`, і імпорт за
назвою створює другу копію кожного класу. Імпортуйте кожен віджет з його власного модуля:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## Запуск

`main()` робить усе, що торкається диска, у такому порядку, а потім створює застосунок і запускає його:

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

`Navigator.__init__` не торкається диска, тому тест може створити його напряму. Він створює `Shell`, а той — рядок
меню, робочий стіл і перший `Manager`. Потім [`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start)
відновлює збережений робочий стіл, запускає таймери і останніми запускає плагіни, не чекаючи на них.

Від застосунку до головних об'єктів — один атрибут:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## Панелі

Панель показує один каталог. Її місце — [`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation),
об'єкт `Location`, який працює для будь-якого диска; `Panel.path` — те саме у вигляді локального `Path`, і на будь-якому
іншому диску він викидає виняток.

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

Список читається в потоці. Код, який переміщує панель, а потім читає `items`, має дочекатися читання (у тестах —
[`LISTED`](16-testing.md#очікування-роботи-в-потоці)).

## Команди

Команда — це невеликий клас, підклас `Event`, названий за командою `cm*` з DN, якщо така була. Вона не містить коду;
обробник — це метод `on_*`, названий за нею в snake case, на віджеті, який на неї відповідає.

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

Клавіша, пункт меню, рядок клавіш і палітра команд — усі надсилають команду від віджета у фокусі; її виконує
найближчий віджет з обробником. Команда, яку ніхто не обробляє, показується сірою. Механізм описано в розділі
[Події, команди та клавіші](05-events-commands-keys.md).

## Додавання команди від початку до кінця

У прикладі до файлового менеджера додається *Панель > Розмір вибраного* на Alt+Z.

**1. Команда** — у `navigator/widgets/manager/commands.py` (і в його `__all__`):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. Обробник.** Метод домішки запускає роботу й одразу повертається; обробник ніколи не чекає на діалог.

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

Однорядковий обробник можна натомість записати в секції `commands:` розмітки, як більшість обробників
`manager.nml`: `ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. Коли її можна виконати.** `refusal()` повертає причину, чому не можна, або `""`; пункт меню показує цю причину
як підказку.

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. Клавіша і пункт меню** — у `manager.nml`: рядок у `keys:` і пункт у меню «Панель».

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

Пункт показує клавішу, яку призначає таблиця; `key='Alt-Z'` потрібен лише для команди, якій жодна таблиця не
призначає клавішу. Команда для всього застосунку натомість іде в `Navigator.keys` і `main_menu.nml`.

**5. Згенеруйте заново і перевірте:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

Рядок команди в `keybindings.ini` — це назва її класу в snake case, тож перейменування класу перейменовує й
призначення клавіші користувача.

## Налаштування

Кожне налаштування — це поле [`Section`](../../reference/navigator/settings.md#section) у спільному `SETTINGS`.
Значення реактивне: код, який читає його в ефекті або прив'язці, стежить за зміною.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

У розмітці прив'яжіться до нього: `visible: SETTINGS.editor.show_options`.

**Щоб додати нове**, потрібен [`Setting`](../../reference/navigator/settings.md#setting) у секції та код, що його
читає. Тип значення за замовчуванням визначає, як розбирається текст файлу; `doc` — це коментар у файлі та підказка
на сторінці налаштувань.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

Прапорцю потім потрібні його назва в кінці кортежу групи сторінки (`BEHAVIOR`, `DISPLAY`) і напис у кінці `items`
відповідного `CheckBoxes` у `.nml` сторінки налаштувань. Нову секцію також додають до `SECTIONS` і анотують у
`Settings`.

Зміна і збереження, як це робить кнопка OK діалогу налаштувань:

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

`save(section=...)` перечитує файл і замінює лише цю секцію, тож ручні правки в інших місцях зберігаються. Із вікна,
яке зберігає часто, використовуйте `navigator.settings.save_or_say(section, app)`, яка повідомляє про збій один раз.

## Диски і `Location`

Файли можуть бути на диску, на сервері, в архіві або в пам'яті. [`Location`](../../reference/navigator/lib/drives/location.md#location)
каже, де саме; [диск](../../reference/navigator/lib/drives/base.md#drive), який для нього знаходить `drive_of()`, читає
й пише там. Код, що має працювати на будь-якому диску, приймає `Location` і ніколи не викликає для нього `open()` чи
`os.*`.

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

Диск оголошує, що він уміє; спитайте його, перш ніж пропонувати команду:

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

## Виконання файлової операції

Для всього, що змінює файли, діють два правила:

- **Поза циклом.** Робота виконується в потоці через [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress),
  яка показує вікно поступу, лише якщо це триває довго. Потік і цикл спільно використовують
  [`Job`](../../reference/navigator/lib/system/job.md#job): звичайні поля і прапорець зупинки, ніколи не віджет і не
  реактивний стан.
- **Через хуки `file.*`.** Спитайте `before` (плагін може відмовити) і повідомте `after`, інакше захисний плагін
  буде обійдено. Хуки оголошено в `navigator/lib/plugins/hooks.py`.

Метод `Manager`, який запускає обробник, що обрізає вибрані файли до нуля:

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

Операція з власним хуком (копіювання, видалення, створення каталогу, перейменування...) використовує
`HOOKS.before(name, **payload)` і `HOOKS.fire(name, **payload)` безпосередньо, як це робить F7:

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

Код у робочому потоці, якому треба щось запитати, використовує `navigator.lib.plugins.hooks.asker(job, origin)`,
яка передає запитання циклу через `Job`. Повніші приклади — тривалі завдання копіювання й видалення:
`navigator/lib/file_ops/filecopy.py` і `fileerase.py`.

## Моделі і база даних

Таблиці Navigator — це документи моделей у `navigator/models/`, по каталогу на кожну, і збираються вони як будь-який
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

Використовуйте їх через клас; база даних відкривається в `main()`, а кожен тест отримує порожню базу `:memory:`.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

Запити швидкі, але це все одно звертання до диска: з обробника робіть їх небагато, а масову роботу виконуйте в потоці.
Моделі, запити і міграцію описано в розділі [База даних](12-database.md).
