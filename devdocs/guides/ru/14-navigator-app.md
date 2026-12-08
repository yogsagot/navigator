<!-- source: c908dedc028d -->
# Navigator изнутри

Файловый менеджер — это приложение navkit, корневой виджет которого — компонент navml. Эта страница показывает, где
что находится, и проходит по изменениям, которые вносят чаще всего: команде, параметру, файловой операции.

## Где что находится

| Путь | Что |
|---|---|
| `navigator/__main__.py` | `main()`, командная строка и [`Navigator`](../../reference/navigator/__main__.md#navigator), приложение |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell), корневой виджет: консоль, рабочий стол, строка меню, командная строка, строка клавиш |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), двухпанельное окно, разделённое на примеси (mixin) по функциям |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel), один список файлов |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | команды, сгруппированные вместе с виджетами, которые их обрабатывают |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md), все разделы `navigator.ini` |
| `navigator/lib/` | модели: диски, файловые операции, просмотрщик, редактор, конфигурация |
| `navigator/models/` | таблицы базы данных, по одному документу модели на каждую |

**Никогда не импортируйте виджет из `navigator.__main__`.** Этот модуль уже загружен как `__main__`, и импорт по имени
создаёт вторую копию каждого класса. Импортируйте каждый виджет из его собственного модуля:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## Запуск

`main()` выполняет всё, что обращается к диску, в таком порядке, затем создаёт приложение и запускает его:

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

`Navigator.__init__` не обращается к диску, поэтому тест может создать приложение напрямую. Он создаёт `Shell`, который
создаёт строку меню, рабочий стол и первый `Manager`. Затем
[`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start) восстанавливает сохранённый рабочий
стол, запускает таймеры и последними, не дожидаясь их, запускает плагины.

Из приложения основные объекты доступны через один атрибут:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## Панели

Панель показывает один каталог. Её место —
[`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation), объект `Location`, который
работает для любого диска; `Panel.path` — то же самое в виде локального `Path`, и на любом другом диске оно выбрасывает
исключение.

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

Список читается в потоке. Код, который перемещает панель, а затем читает `items`, должен дождаться чтения (в тестах —
[`LISTED`](16-testing.md#ожидание-работы-в-потоке)).

## Команды

Команда — это небольшой класс, подкласс `Event`, названный по команде DN `cm*`, если такая была. Кода в нём нет;
обработчик — это метод `on_*`, названный по команде в snake case, у виджета, который на неё отвечает.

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

Клавиша, пункт меню, строка клавиш и палитра команд — все они отправляют команду от виджета с фокусом; выполняет её
ближайший виджет с обработчиком. Команда, которую никто не обрабатывает, показывается серой. Механизм описан в разделе
[События, команды и клавиши](05-events-commands-keys.md).

## Добавление команды от начала до конца

В примере в файловый менеджер добавляется *Панель > Размер выделения* на Alt+Z.

**1. Команда** — в `navigator/widgets/manager/commands.py` (и в его `__all__`):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. Обработчик.** Метод примеси запускает работу и сразу возвращается; обработчик никогда не ожидает диалог.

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

Однострочник можно вместо этого поместить в раздел `commands:` разметки, как сделано с большинством команд
`manager.nml`: `ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. Когда её можно выполнить.** `refusal()` возвращает причину отказа или `""`; пункт меню показывает причину как
подсказку.

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. Клавиша и пункт меню** — в `manager.nml`: строка в `keys:` и пункт в меню «Панель».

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

Пункт показывает клавишу, назначенную таблицей; `key='Alt-Z'` нужен только для команды, которую не назначает ни одна
таблица. Команда для всего приложения помещается вместо этого в `Navigator.keys` и `main_menu.nml`.

**5. Сгенерировать заново и проверить:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

Строка команды в `keybindings.ini` — это имя её класса в snake case, поэтому переименование класса переименовывает и
назначение клавиши у пользователя.

## Параметры

Каждый параметр — это поле [`Section`](../../reference/navigator/settings.md#section) в общем объекте `SETTINGS`.
Значение реактивно: код, который читает его в эффекте или привязке, следует за изменением.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

В разметке к нему привязываются: `visible: SETTINGS.editor.show_options`.

**Добавить параметр** — значит добавить [`Setting`](../../reference/navigator/settings.md#setting) в раздел вместе с
кодом, который его читает. Тип значения по умолчанию определяет, как разбирается текст файла; `doc` — это комментарий в
файле и подсказка на странице настройки.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

Флажку тогда нужно его имя в конце кортежа группы страницы (`BEHAVIOR`, `DISPLAY`) и надпись в конце `items` этого
`CheckBoxes` в `.nml` страницы настройки. Новый раздел также добавляется в `SECTIONS` и аннотируется в `Settings`.

Изменение и сохранение — так, как это делает OK диалога настройки:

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

`save(section=...)` перечитывает файл и заменяет только этот раздел, поэтому правки, сделанные вручную в других местах,
сохраняются. Из окна, которое сохраняет часто, используйте `navigator.settings.save_or_say(section, app)`: он сообщает
о сбое один раз.

## Диски и `Location`

Файлы могут быть на диске, на сервере, в архиве или в памяти.
[`Location`](../../reference/navigator/lib/drives/location.md#location) говорит, где именно;
[диск](../../reference/navigator/lib/drives/base.md#drive), который `drive_of()` для него находит, там читает и пишет.
Код, рассчитанный на работу с любым диском, принимает `Location` и никогда не вызывает для него `open()` или `os.*`.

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

Диск объявляет, что он умеет; спрашивайте его, прежде чем предлагать команду:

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

## Выполнение файловой операции

Для всего, что изменяет файлы, действуют два правила:

- **Вне цикла.** Работа выполняется в потоке через
  [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress), который показывает окно
  хода выполнения, только если она затягивается. Поток и цикл разделяют
  [`Job`](../../reference/navigator/lib/system/job.md#job): простые поля и флаг остановки, никогда не виджет и не
  реактивное состояние.
- **Через хуки `file.*`.** Спросите `before` (плагин может отказать) и сообщите `after`, иначе плагин-страж будет
  обойдён. Хуки объявлены в `navigator/lib/plugins/hooks.py`.

Метод Manager, запускаемый обработчиком, который усекает выделенные файлы:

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

Операция с собственным хуком (копирование, удаление, mkdir, переименование...) использует `HOOKS.before(name, **payload)`
и `HOOKS.fire(name, **payload)` напрямую, как это делает F7:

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

Рабочий код, которому нужно задать вопрос из своего потока, использует `navigator.lib.plugins.hooks.asker(job, origin)`:
он передаёт вопрос циклу через задание. Более полные примеры — долгие задания копирования и удаления:
`navigator/lib/file_ops/filecopy.py` и `fileerase.py`.

## Модели и база данных

Таблицы Navigator — это документы моделей в `navigator/models/`, по каталогу на каждую, собираемые как любой компонент:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

Пользуйтесь ими через класс; база данных открывается в `main()`, и каждый тест получает пустую базу `:memory:`.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

Запросы быстрые, но это всё же обращение к диску: из обработчика делайте их немного, а массовую работу выполняйте в
потоке. [База данных](12-database.md) описывает модели, запросы и миграцию.
