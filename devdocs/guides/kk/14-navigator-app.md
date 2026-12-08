<!-- source: c908dedc028d -->
# Navigator-дың ішкі құрылысы

Файл менеджері — түбір виджеті navml компоненті болып табылатын navkit қолданбасы. Бұл бет не қайда орналасқанын көрсетеді және жиі жасалатын өзгерістерді қадамдап түсіндіреді: пәрмен, баптау, файл операциясы.

## Не қайда орналасқан

| Жол | Не |
|---|---|
| `navigator/__main__.py` | `main()`, пәрмен жолы және [`Navigator`](../../reference/navigator/__main__.md#navigator), қолданбаның өзі |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell), түбір виджет: консоль, жұмыс үстелі, мәзір жолы, пәрмен жолы, перне жолағы |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), мүмкіндіктер бойынша қоспаларға бөлінген екі панельді терезе |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel), бір файл тізімі |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | пәрмендер, оларды өңдейтін виджеттермен бірге топтастырылған |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md), `navigator.ini` файлының барлық бөлімдері |
| `navigator/lib/` | модельдер: дискілер, файл операциялары, қарау құралы, редактор, конфигурация |
| `navigator/models/` | дерекқор кестелері, әрқайсысы бір модель құжаты |

**Виджетті ешқашан `navigator.__main__` модулінен импорттамаңыз.** Бұл модуль `__main__` ретінде әлдеқашан жүктелген, ал оны атымен импорттау әр кластың екінші көшірмесін жасайды. Әр виджетті өз модулінен импорттаңыз:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## Іске қосылу

`main()` дискіге қатысты барлық әрекетті осы ретпен орындайды, содан кейін қолданбаны құрып, іске қосады:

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

`Navigator.__init__` дискіге тиіспейді, сондықтан тест оны тікелей құра алады. Ол `Shell` жасайды, ал ол мәзір жолын, жұмыс үстелін және бірінші `Manager` данасын жасайды. Одан кейін [`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start) сақталған жұмыс үстелін қалпына келтіреді, таймерлерді іске қосады және ең соңында плагиндерді оларды күтпестен іске қосады.

Қолданбадан негізгі нысандарға бір атрибут арқылы жетуге болады:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## Панельдер

Панель бір буманы көрсетеді. Оның орны — [`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation), кез келген дискіде жұмыс істейтін `Location`; `Panel.path` — сол орын жергілікті `Path` ретінде, ал кез келген басқа дискіде ерекше жағдай лақтырады.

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

Тізім ағында оқылады. Панельді жылжытып, содан кейін `items` оқитын код оқудың аяқталуын күтуі керек (тесттерде — [`LISTED`](16-testing.md#ағындағы-жұмысты-күту)).

## Пәрмендер

Пәрмен — шағын класс, `Event` ішкі класы, ол бар болса DN-нің `cm*` пәрменінің атымен аталады. Онда код жоқ; өңдеуіш — оған жауап беретін виджеттегі, пәрмен атымен snake case түрінде аталған `on_*` әдісі.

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

Перне, мәзір тармағы, перне жолағы және пәрмендер палитрасы — бәрі пәрменді фокустағы виджеттен шығарады; өңдеуіші бар ең жақын виджет оны орындайды. Ешкім өңдемейтін пәрмен сұр түспен көрсетіледі. Механизмі үшін [Оқиғалар, пәрмендер және пернелер](05-events-commands-keys.md) бетін қараңыз.

## Пәрменді басынан аяғына дейін қосу

Мысал файл менеджеріне Alt+Z пернесіндегі *Панель > Таңдау өлшемі* тармағын қосады.

**1. Пәрмен**, `navigator/widgets/manager/commands.py` ішінде (және оның `__all__` тізімінде):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. Өңдеуіш.** Қоспа әдісі жұмысты бастайды да, бірден қайтады; өңдеуіш ешқашан диалогты күтпейді (await).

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

Бір жолдық код оның орнына белгілеудің `commands:` бөліміне орналаса алады, `manager.nml` ішіндегілердің көбі сияқты: `ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. Қашан орындалуы мүмкін.** `refusal()` себебін немесе `""` қайтарады; мәзір тармағы себепті өз кеңесі ретінде көрсетеді.

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. Перне және мәзір тармағы**, `manager.nml` ішінде: `keys:` бөліміндегі бір жол және *Панель* мәзіріндегі бір тармақ.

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

Тармақ кесте байлаған пернені көрсетеді; `key='Alt-Z'` тек ешбір кесте байламаған пәрмен үшін ғана. Бүкіл қолданбаға арналған пәрмен оның орнына `Navigator.keys` пен `main_menu.nml` ішіне жазылады.

**5. Қайта генерациялау және тексеру:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

`keybindings.ini` ішіндегі пәрменнің жолы — оның snake case түріндегі класс атауы, сондықтан класты қайта атау пайдаланушының перне тағайындауын да қайта атайды.

## Баптаулар

Әр баптау — ортақ `SETTINGS` ішіндегі [`Section`](../../reference/navigator/settings.md#section) өрісі. Мән реактивті: оны эффектте немесе байлауда оқитын код өзгеріске ілеседі.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

Белгілеуде оған байлаңыз: `visible: SETTINGS.editor.show_options`.

**Жаңасын қосу** дегеніміз — бөлімге [`Setting`](../../reference/navigator/settings.md#setting) және оны оқитын код қосу. Әдепкі мәннің түрі файл мәтінінің қалай талданатынын анықтайды; `doc` — файлдағы түсініктеме және баптау бетіндегі кеңес.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

Содан кейін жалауша үшін оның атауы беттің топтық кортежінің (`BEHAVIOR`, `DISPLAY`) соңына, ал жазуы баптау бетінің `.nml` файлындағы сол `CheckBoxes` элементінің `items` тізімінің соңына қосылуы керек. Жаңа бөлім сонымен қатар `SECTIONS` ішіне қосылады және `Settings` ішінде аннотацияланады.

Диалог терезесіндегі OK істейтіндей өзгерту және сақтау:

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

`save(section=...)` файлды қайта оқиды және тек сол бөлімді ауыстырады, сондықтан басқа жердегі қолмен жасалған түзетулер сақталады. Жиі сақтайтын терезеден `navigator.settings.save_or_say(section, app)` қолданыңыз, ол сәтсіздік туралы бір рет хабарлайды.

## Дискілер және `Location`

Файлдар дискіде, серверде, мұрағатта немесе жадта болуы мүмкін. [`Location`](../../reference/navigator/lib/drives/location.md#location) қайда екенін айтады; `drive_of()` ол үшін тапқан [диск](../../reference/navigator/lib/drives/base.md#drive) сол жерде оқиды және жазады. Кез келген дискіде жұмыс істеуге арналған код `Location` қабылдайды және оған ешқашан `open()` немесе `os.*` шақырмайды.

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

Диск не істей алатынын жариялайды; пәрменді ұсынбас бұрын сұраңыз:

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

## Файл операциясын орындау

Файлдарды өзгертетін кез келген нәрсеге екі ереже қолданылады:

- **Циклден тыс.** Жұмыс ағында [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress) арқылы орындалады, ол прогресс терезесін тек жұмыс ұзаққа созылса ғана көрсетеді. Ағын мен цикл [`Job`](../../reference/navigator/lib/system/job.md#job) нысанын бөліседі: қарапайым өрістер мен тоқтату жалауы, ешқашан виджет немесе реактивті күй емес.
- **`file.*` хуктары арқылы.** `before` сұраңыз (плагин бас тарта алады) және `after` хабарлаңыз, әйтпесе қорғаушы плагин айналып өтіледі. Хуктар `navigator/lib/plugins/hooks.py` ішінде жарияланған.

Өңдеуіш іске қосатын, таңдалған файлдарды қысқартатын Manager әдісі:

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

Өз хугы бар операция (көшіру, жою, бума жасау, қайта атау...) F7 сияқты `HOOKS.before(name, **payload)` және `HOOKS.fire(name, **payload)` функцияларын тікелей қолданады:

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

Өз ағынынан сұрақ қоюы керек жұмысшы `navigator.lib.plugins.hooks.asker(job, origin)` қолданады, ол сұрақты job арқылы циклге жеткізеді. Ұзақ көшіру және жою тапсырмалары — толығырақ мысалдар: `navigator/lib/file_ops/filecopy.py` және `fileerase.py`.

## Модельдер және дерекқор

Navigator кестелері — `navigator/models/` ішіндегі модель құжаттары, әрқайсысы өз бумасында, кез келген компонент сияқты құрылады:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

Оларды класс арқылы қолданыңыз; дерекқор `main()` ішінде ашылады, ал әр тест бос `:memory:` дерекқорын алады.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

Сұраулар жылдам, бірақ бәрібір дискіге қатынау: өңдеуіштен оларды аз жасаңыз, ал көлемді жұмысты ағында орындаңыз. Модельдер, сұраулар және миграция туралы [Дерекқор](12-database.md) бетінде.
