<!-- source: c908dedc028d -->
# Внатре во Navigator

Управувачот со датотеки е апликација на navkit чиј корен виџет е компонента на navml. Оваа страница покажува каде што
се наоѓаат работите и ги минува измените што најчесто се прават: команда, поставка, операција со датотеки.

## Каде што се наоѓаат работите

| Патека | Што |
|---|---|
| `navigator/__main__.py` | `main()`, командната линија и [`Navigator`](../../reference/navigator/__main__.md#navigator), апликацијата |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell), коренот виџет: конзола, работна површина, лента со менија, командна линија, лента со тастери |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), прозорецот со два панела, поделен на миксини по функција |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel), една листа датотеки |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | командите, групирани со виџетите што ги ракуваат |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md), секој дел од `navigator.ini` |
| `navigator/lib/` | моделите: уреди, операции со датотеки, прегледувач, уредувач, конфигурација |
| `navigator/models/` | табелите на базата на податоци, по еден документ на модел |

**Никогаш не увезувајте виџет од `navigator.__main__`.** Тој модул е веќе вчитан како `__main__`, а неговото увезување
по име прави втора копија од секоја класа. Секој виџет увезувајте го од неговиот модул:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## Стартување

`main()` прави сè што го допира дискот, по овој редослед, потоа ја гради апликацијата и ја извршува:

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

`Navigator.__init__` не допира диск, па затоа тест може директно да направи еден. Тој го прави `Shell`, кој ги прави
лентата со менија, работната површина и првиот `Manager`. [`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start)
потоа ја враќа зачуваната работна површина, ги вклучува тајмерите и на крајот ги стартува приклучоците, без да ги чека.

Од апликацијата, главните објекти се на еден атрибут оддалеченост:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## Панели

Панелот прикажува една папка. Неговото место е [`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation),
`Location`, што работи за секој уред; `Panel.path` е истото како локална `Path` и фрла исклучок на секој друг уред.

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

Листата се чита на нишка. Код што го поместува панелот, а потоа го чита `items`, мора да го почека читањето (во
тестовите, [`LISTED`](16-testing.md#чекање-на-работа-на-нишка)).

## Команди

Командата е мала класа, подкласа на `Event`, именувана по командата `cm*` на DN таму каде што постоела. Таа не носи
код; ракувачот е метод `on_*` именуван по неа во snake case, на виџетот што одговара на неа.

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

Тастер, ставка од менито, лентата со тастери и палетата на команди сите ја испраќаат командата од виџетот во фокус;
ја извршува најблискиот виџет што има ракувач. Команда што никој не ја ракува е сивкава. Механизмот е опишан во
[Настани, команди и тастери](05-events-commands-keys.md).

## Додавање команда, од почеток до крај

Примерот му додава на управувачот со датотеки *Панел > Големина на означувањето* на Alt+Z.

**1. Командата**, во `navigator/widgets/manager/commands.py` (и во неговиот `__all__`):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. Ракувачот.** Метод на миксин ја започнува работата и веднаш се враќа; ракувачот никогаш не чека дијалог.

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

Командата од еден ред може наместо тоа да оди во делот `commands:` од означувањето, како повеќето во `manager.nml`:
`ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. Кога смее да се изврши.** `refusal()` враќа зошто не, или `""`; ставката од менито ја прикажува причината како
свој совет.

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. Тастерот и ставката од менито**, во `manager.nml`: ред во `keys:` и ставка во менито *Панел*.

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

Ставката го прикажува тастерот што го врзува табелата; `key='Alt-Z'` е само за команда што ниедна табела не ја
врзува. Команда за целата апликација оди наместо тоа во `Navigator.keys` и `main_menu.nml`.

**5. Регенерирајте и проверете:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

Редот на командата во `keybindings.ini` е името на нејзината класа во snake case, па преименувањето на класата ја
преименува и кратенката на корисникот.

## Поставки

Секоја поставка е поле на [`Section`](../../reference/navigator/settings.md#section) на заедничкиот `SETTINGS`.
Вредноста е реактивна: код што ја чита во ефект или врзување ја следи промената.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

Во означувањето, врзете се за неа: `visible: SETTINGS.editor.show_options`.

**Додавањето поставка** значи [`Setting`](../../reference/navigator/settings.md#setting) на делот, со кодот што ја
чита. Типот на стандардната вредност одлучува како се парсира текстот од датотеката; `doc` е коментарот во
датотеката и советот на страницата за поставување.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

Полето за избор потоа бара свое име на крајот од торката на групата на страницата (`BEHAVIOR`, `DISPLAY`) и натпис на
крајот од `items` на тие `CheckBoxes` во `.nml` на страницата за поставување. Нов дел се додава и во `SECTIONS` и се
анотира на `Settings`.

Менување и зачувување, како што прави копчето OK на дијалогот за поставување:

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

`save(section=...)` ја чита датотеката повторно и го заменува само тој дел, па рачните измени на други места
остануваат. Од прозорец што често зачувува, користете `navigator.settings.save_or_say(section, app)`, кој пријавува
неуспех само еднаш.

## Уреди и `Location`

Датотеките можат да бидат на дискот, на сервер, во архива или во меморијата. [`Location`](../../reference/navigator/lib/drives/location.md#location)
кажува каде; [уредот](../../reference/navigator/lib/drives/base.md#drive) што `drive_of()` го наоѓа за неа чита и
запишува таму. Код наменет да работи на секој уред зема `Location` и никогаш не повикува `open()` или `os.*` врз неа.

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

Уредот изјавува што може да прави; прашајте го пред да понудите команда:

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

## Извршување операција со датотеки

Две правила важат за сè што менува датотеки:

- **Надвор од циклусот.** Работата се извршува на нишка преку [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress),
  кој прикажува дијалог со напредок само ако трае долго. Нишката и циклусот делат
  [`Job`](../../reference/navigator/lib/system/job.md#job): обични полиња и знаменце за запирање, никогаш виџет или
  реактивна состојба.
- **Преку куките `file.*`.** Прашајте `before` (приклучокот може да одбие) и известете `after`, инаку приклучокот
  чувар е заобиколен. Куките се декларирани во `navigator/lib/plugins/hooks.py`.

Метод на `Manager` стартуван од ракувач, што ги скратува означените датотеки:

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

Операција со сопствена кука (копирање, бришење, mkdir, преименување...) директно користи `HOOKS.before(name, **payload)`
и `HOOKS.fire(name, **payload)`, како што прави F7:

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

Работник што мора да праша од својата нишка користи `navigator.lib.plugins.hooks.asker(job, origin)`, кој го
поставува прашањето до циклусот преку `Job`. Подолгите задачи за копирање и бришење се поцелосните примери:
`navigator/lib/file_ops/filecopy.py` и `fileerase.py`.

## Модели и базата на податоци

Табелите на Navigator се документи на модели под `navigator/models/`, секој во своја папка, изградени како секоја
компонента:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

Користете ги преку класата; базата на податоци се отвора во `main()`, а секој тест добива празна `:memory:` база.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

Барањата се брзи, но сепак се пристап до дискот: од ракувач, нека бидат малку, а масовната работа правете ја на нишка.
[Базата на податоци](12-database.md) ги опфаќа моделите, барањата и миграцијата.
