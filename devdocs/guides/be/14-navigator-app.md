<!-- source: c908dedc028d -->
# Navigator знутры

Файлавы менеджар — гэта праграма navkit, каранёвы віджэт якой — кампанент navml. Гэтая старонка паказвае, дзе што
знаходзіцца, і праходзіць па зменах, якія ўносяць найчасцей: каманда, налада, файлавая аперацыя.

## Дзе што знаходзіцца

| Шлях | Што |
|---|---|
| `navigator/__main__.py` | `main()`, камандны радок і [`Navigator`](../../reference/navigator/__main__.md#navigator), праграма |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell), каранёвы віджэт: кансоль, працоўны стол, радок меню, камандны радок, радок клавіш |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), двухпанэльнае акно, падзеленае на дамешкі (mixin) па функцыях |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel), адзін спіс файлаў |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | каманды, згрупаваныя разам з віджэтамі, якія іх апрацоўваюць |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md), усе раздзелы `navigator.ini` |
| `navigator/lib/` | мадэлі: дыскі, файлавыя аперацыі, праглядальнік, рэдактар, канфігурацыя |
| `navigator/models/` | табліцы базы даных, па адным дакуменце мадэлі на кожную |

**Ніколі не імпартуйце віджэт з `navigator.__main__`.** Гэты модуль ужо загружаны як `__main__`, і імпарт па імені
стварае другую копію кожнага класа. Імпартуйце кожны віджэт з яго ўласнага модуля:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## Запуск

`main()` выконвае ўсё, што звяртаецца да дыска, у такім парадку, потым стварае праграму і запускае яе:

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

`Navigator.__init__` не звяртаецца да дыска, таму тэст можа стварыць праграму напрамую. Ён стварае `Shell`, які
стварае радок меню, працоўны стол і першы `Manager`. Потым
[`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start) аднаўляе захаваны працоўны стол,
запускае таймеры і апошнімі, не чакаючы іх, запускае плагіны.

З праграмы асноўныя аб'екты даступныя праз адзін атрыбут:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## Панэлі

Панэль паказвае адну тэчку. Яе месца —
[`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation), аб'ект `Location`, які
працуе для любога дыска; `Panel.path` — тое ж самае ў выглядзе лакальнага `Path`, і на любым іншым дыску ён
выклікае выключэнне.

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

Спіс чытаецца ў патоку. Код, які перамяшчае панэль, а потым чытае `items`, павінен дачакацца чытання (у тэстах —
[`LISTED`](16-testing.md#чаканне-працы-ў-патоку)).

## Каманды

Каманда — гэта невялікі клас, падклас `Event`, названы паводле каманды DN `cm*`, калі такая была. Кода ў ім няма;
апрацоўшчык — гэта метад `on_*`, названы паводле каманды ў snake case, у віджэта, які на яе адказвае.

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

Клавіша, пункт меню, радок клавіш і палітра каманд — усе яны адпраўляюць каманду ад віджэта з фокусам; выконвае яе
бліжэйшы віджэт з апрацоўшчыкам. Каманда, якую ніхто не апрацоўвае, паказваецца шэрай. Механізм апісаны ў раздзеле
[Падзеі, каманды і клавішы](05-events-commands-keys.md).

## Даданне каманды ад пачатку да канца

У прыкладзе ў файлавы менеджар дадаецца *Панэль > Памер пазначэння* на Alt+Z.

**1. Каманда** — у `navigator/widgets/manager/commands.py` (і ў яго `__all__`):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. Апрацоўшчык.** Метад дамешка запускае працу і адразу вяртаецца; апрацоўшчык ніколі не чакае дыялог.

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

Аднарадковік можна замест гэтага змясціць у раздзел `commands:` разметкі, як зроблена з большасцю каманд
`manager.nml`: `ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. Калі яе можна выканаць.** `refusal()` вяртае прычыну адмовы або `""`; пункт меню паказвае прычыну як падказку.

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. Клавіша і пункт меню** — у `manager.nml`: радок у `keys:` і пункт у меню *Панэль*.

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

Пункт паказвае клавішу, якую прызначае табліца; `key='Alt-Z'` патрэбны толькі для каманды, якую не прызначае ніводная
табліца. Каманда для ўсёй праграмы змяшчаецца замест гэтага ў `Navigator.keys` і `main_menu.nml`.

**5. Згенераваць нанова і праверыць:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

Радок каманды ў `keybindings.ini` — гэта імя яе класа ў snake case, таму перайменаванне класа перайменоўвае і
спалучэнне клавіш карыстальніка.

## Налады

Кожная налада — гэта поле [`Section`](../../reference/navigator/settings.md#section) у агульным аб'екце `SETTINGS`.
Значэнне рэактыўнае: код, які чытае яго ў эфекце або прывязцы, сочыць за зменай.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

У разметцы да яго прывязваюцца: `visible: SETTINGS.editor.show_options`.

**Дадаць наладу** — значыць дадаць [`Setting`](../../reference/navigator/settings.md#setting) у раздзел разам з
кодам, які яе чытае. Тып значэння па змаўчанні вызначае, як разбіраецца тэкст файла; `doc` — гэта каментарый у
файле і падказка на старонцы налад.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

Сцяжку тады патрэбна яго імя ў канцы картэжа групы старонкі (`BEHAVIOR`, `DISPLAY`) і надпіс у канцы `items` гэтага
`CheckBoxes` у `.nml` старонкі налад. Новы раздзел таксама дадаецца ў `SECTIONS` і анатуецца ў `Settings`.

Змяненне і захаванне — так, як гэта робіць OK дыялогавага акна налад:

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

`save(section=...)` перачытвае файл і замяняе толькі гэты раздзел, таму праўкі, зробленыя ўручную ў іншых месцах,
захоўваюцца. З акна, якое захоўвае часта, выкарыстоўвайце `navigator.settings.save_or_say(section, app)`: ён
паведамляе пра збой адзін раз.

## Дыскі і `Location`

Файлы могуць быць на дыску, на серверы, у архіве або ў памяці.
[`Location`](../../reference/navigator/lib/drives/location.md#location) кажа, дзе менавіта;
[дыск](../../reference/navigator/lib/drives/base.md#drive), які `drive_of()` для яго знаходзіць, там чытае і піша.
Код, разлічаны на працу з любым дыскам, прымае `Location` і ніколі не выклікае для яго `open()` або `os.*`.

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

Дыск аб'яўляе, што ён умее; пытайцеся ў яго, перш чым прапаноўваць каманду:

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

## Выкананне файлавай аперацыі

Для ўсяго, што змяняе файлы, дзейнічаюць два правілы:

- **Па-за цыклам.** Праца выконваецца ў патоку праз
  [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress), які паказвае акно
  ходу выканання, толькі калі яна зацягваецца. Паток і цыкл падзяляюць
  [`Job`](../../reference/navigator/lib/system/job.md#job): простыя палі і сцяг спынення, ніколі не віджэт і не
  рэактыўны стан.
- **Праз хукі `file.*`.** Спытайце `before` (плагін можа адмовіць) і паведаміце `after`, інакш плагін-ахоўнік будзе
  абыдзены. Хукі аб'яўлены ў `navigator/lib/plugins/hooks.py`.

Метад Manager, які запускае апрацоўшчык і які абразае пазначаныя файлы:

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

Аперацыя з уласным хукам (капіраванне, выдаленне, mkdir, перайменаванне...) выкарыстоўвае
`HOOKS.before(name, **payload)` і `HOOKS.fire(name, **payload)` напрамую, як гэта робіць F7:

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

Працоўны код, якому трэба задаць пытанне са свайго патоку, выкарыстоўвае
`navigator.lib.plugins.hooks.asker(job, origin)`: ён перадае пытанне цыклу праз заданне. Больш поўныя прыклады —
доўгія заданні капіравання і выдалення: `navigator/lib/file_ops/filecopy.py` і `fileerase.py`.

## Мадэлі і база даных

Табліцы Navigator — гэта дакументы мадэляў у `navigator/models/`, па тэчцы на кожную, і збіраюцца яны як любы
кампанент:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

Карыстайцеся імі праз клас; база даных адкрываецца ў `main()`, і кожны тэст атрымлівае пустую базу `:memory:`.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

Запыты хуткія, але гэта ўсё ж звароты да дыска: з апрацоўшчыка рабіце іх няшмат, а масавую працу выконвайце ў
патоку. [База даных](12-database.md) апісвае мадэлі, запыты і міграцыю.
