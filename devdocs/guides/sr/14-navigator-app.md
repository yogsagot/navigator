<!-- source: c908dedc028d -->
# Унутрашњост програма Navigator

Управник датотека је navkit апликација чији је коренски виџет navml компонента. Ова страница показује где се шта налази и пролази кроз измене које се најчешће праве: наредбу, подешавање, операцију над датотекама.

## Где се шта налази

| Путања | Шта |
|---|---|
| `navigator/__main__.py` | `main()`, аргументи командне линије и [`Navigator`](../../reference/navigator/__main__.md#navigator), апликација |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell), коренски виџет: конзола, радна површ, трака менија, наредбени ред, трака тастера |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), прозор са два панела, подељен на миксине (mixin) по функцијама |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel), један списак датотека |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | наредбе, груписане уз виџете који их обрађују |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md), сваки одељак датотеке `navigator.ini` |
| `navigator/lib/` | модели: уређаји, операције над датотекама, прегледач, уређивач, конфигурација |
| `navigator/models/` | табеле базе података, по један документ модела за сваку |

**Никада не увозите виџет из `navigator.__main__`.** Тај модул је већ учитан као `__main__`, а увоз по имену прави другу копију сваке класе. Сваки виџет увезите из његовог сопственог модула:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## Покретање

`main()` ради све што дира диск, овим редом, а затим прави апликацију и покреће је:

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

`Navigator.__init__` не дира диск, због чега тест може директно да га направи. Он прави `Shell`, који прави траку менија, радну површ и први `Manager`. [`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start) затим враћа сачувану радну површ, покреће тајмере и на крају покреће прикључке, не чекајући на њих.

Из апликације су главни објекти на један атрибут удаљености:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## Панели

Панел приказује једну фасциклу. Његово место је [`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation), `Location`, који ради за сваки уређај; `Panel.path` је исто као локални `Path` и баца изузетак на сваком другом уређају.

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

Списак се чита у нити. Код који помера панел, а затим чита `items`, мора сачекати читање (у тестовима, [`LISTED`](16-testing.md#чекање-на-посао-у-нити)).

## Наредбе

Наредба је мала класа, поткласа класе `Event`, названа по DN-овој наредби `cm*` где је таква постојала. Она не носи код; руковалац (handler) је метода `on_*` названа по њој у snake case облику, на виџету који на њу одговара.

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

Тастер, ставка менија, трака тастера и палета наредби сви емитују наредбу из виџета који има фокус; најближи виџет са руковаоцем је извршава. Наредба коју нико не обрађује је засивљена. Механизам је описан у [Догађаји, наредбе и тастери](05-events-commands-keys.md).

## Додавање наредбе, од почетка до краја

Пример додаје управнику датотека ставку *Панел > Величина избора* на Alt+Z.

**1. Наредба**, у `navigator/widgets/manager/commands.py` (и у његовом `__all__`):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. Руковалац.** Метода миксина покреће посао и одмах се враћа; руковалац никада не чека (await) на дијалог.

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

Наредба од једног реда може уместо тога да иде у одељак `commands:` означавања, као већина оних у `manager.nml`: `ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. Када сме да се изврши.** `refusal()` враћа разлог зашто не, или `""`; ставка менија приказује разлог као своју напомену (tooltip).

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. Тастер и ставка менија**, у `manager.nml`: ред у `keys:` и ставка у менију *Панел*.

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

Ставка приказује тастер који табела везује; `key='Alt-Z'` је само за наредбу коју ниједна табела не везује. Наредба за целу апликацију иде уместо тога у `Navigator.keys` и `main_menu.nml`.

**5. Поново генеришите и проверите:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

Ред наредбе у `keybindings.ini` је име њене класе у snake case облику, па преименовање класе преименује и корисникову пречицу тастатуре.

## Подешавања

Свако подешавање је поље неког [`Section`](../../reference/navigator/settings.md#section) на заједничком `SETTINGS`. Вредност је реактивна: код који је чита у ефекту или везивању прати промену.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

У означавању, вежите се за њу: `visible: SETTINGS.editor.show_options`.

**Додавање новог** значи [`Setting`](../../reference/navigator/settings.md#setting) у одељку, заједно са кодом који га чита. Тип подразумеване вредности одређује како се текст датотеке рашчлањује; `doc` је коментар у датотеци и напомена на страници подешавања.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

Поље за потврду тада треба своје име на крају групне торке странице (`BEHAVIOR`, `DISPLAY`) и натпис на крају `items` тог `CheckBoxes` у `.nml` датотеци странице подешавања. Нови одељак се такође додаје у `SECTIONS` и анотира на `Settings`.

Мењање и чување, као што ради дугме OK дијалога подешавања:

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

`save(section=...)` поново чита датотеку и замењује само тај одељак, па ручне измене на другим местима опстају. Из прозора који често чува, користите `navigator.settings.save_or_say(section, app)`, који неуспех пријављује једном.

## Уређаји и `Location`

Датотеке могу бити на диску, на серверу, у архиви или у меморији. [`Location`](../../reference/navigator/lib/drives/location.md#location) каже где; [уређај](../../reference/navigator/lib/drives/base.md#drive) који `drive_of()` за њега нађе чита и пише тамо. Код намењен раду на сваком уређају прима `Location` и никада на њему не позива `open()` нити `os.*`.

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

Уређај изјављује шта уме; питајте пре него што понудите наредбу:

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

## Извођење операције над датотекама

За све што мења датотеке важе два правила:

- **Ван петље.** Посао се изводи у нити преко [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress), која приказује дијалог напретка само ако траје дуго. Нит и петља деле [`Job`](../../reference/navigator/lib/system/job.md#job): обична поља и заставицу за заустављање, никада виџет или реактивно стање.
- **Кроз куке `file.*`.** Питајте `before` (прикључак може да одбије) и јавите `after`, иначе се прикључак-чувар заобилази. Куке су декларисане у `navigator/lib/plugins/hooks.py`.

Метода класе Manager коју покреће руковалац, а која своди изабране датотеке на нулту дужину:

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

Операција са сопственом куком (копирање, брисање, прављење фасцикле, преименовање...) директно користи `HOOKS.before(name, **payload)` и `HOOKS.fire(name, **payload)`, као што ради F7:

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

Радник који мора да пита из своје нити користи `navigator.lib.plugins.hooks.asker(job, origin)`, који питање прослеђује петљи кроз посао. Дуготрајни послови копирања и брисања су потпунији примери: `navigator/lib/file_ops/filecopy.py` и `fileerase.py`.

## Модели и база података

Табеле програма Navigator су документи модела у `navigator/models/`, сваки у својој фасцикли, грађени као свака компонента:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

Користите их преко класе; база се отвара у `main()`, а сваки тест добија празну `:memory:` базу.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

Упити су брзи, али су ипак приступ диску: из руковаоца их нека буде мало, а масовни посао радите у нити. [База података](12-database.md) описује моделе, упите и миграцију.
