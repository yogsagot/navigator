<!-- source: c908dedc028d -->
# Navigator ичинен

Файл менеджери -- тамыр виджети navml компоненти болгон navkit тиркемеси. Бул барак эмне кайда жайгашканын
көрсөтөт жана эң көп жасалуучу өзгөртүүлөрдү кадам-кадамы менен карайт: буйрук, жөндөө, файл операциясы.

## Эмне кайда жайгашкан

| Жол | Эмне |
|---|---|
| `navigator/__main__.py` | `main()`, буйрук сабы жана [`Navigator`](../../reference/navigator/__main__.md#navigator) -- тиркеме |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell) -- тамыр виджет: консоль, иш такта, меню тилкеси, буйрук сабы, баскыч тилкеси |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager) -- эки панелдүү терезе, мүмкүнчүлүктөр боюнча аралашмаларга бөлүнгөн |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel) -- бир файлдар тизмеси |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | буйруктар, аларды иштеткен виджеттер менен топтолгон |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md) -- `navigator.ini` файлынын ар бир бөлүмү |
| `navigator/lib/` | моделдер: дисктер, файл операциялары, көрүүчү, редактор, конфигурация |
| `navigator/models/` | маалымат базасынын таблицалары, ар бири бир модель документи |

**Виджетти эч качан `navigator.__main__` модулунан импорттобоңуз.** Ал модуль `__main__` катары жүктөлгөн, аны аты
менен импорттоо ар бир класстын экинчи нускасын түзөт. Ар бир виджетти өз модулунан импорттоңуз:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## Ишке киргизүү

`main()` дискке тийген нерселердин баарын ушул тартипте аткарат, андан кийин тиркемени түзүп, аны иштетет:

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

`Navigator.__init__` дискке тийбейт, ошондуктан тест аны түз эле түзө алат. Ал `Shell` түзөт, ал болсо меню
тилкесин, иш тактаны жана биринчи `Manager` түзөт.
[`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start) андан кийин сакталган иш тактаны
калыбына келтирет, таймерлерди иштетет жана плагиндерди эң акырында, аларды күтпөстөн иштетет.

Тиркемеден негизги объекттерге бир атрибут аркылуу жетсе болот:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## Панелдер

Панель бир папканы көрсөтөт. Анын орду --
[`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation), каалаган дискте иштеген
`Location`; `Panel.path` -- ошол эле нерсе жергиликтүү `Path` катары, башка дискте ал өзгөчө кырдаал чыгарат.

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

Тизме агымда окулат. Панелди жылдырып, андан кийин `items` окуган код окуунун бүтүшүн күтүшү керек (тесттерде
[`LISTED`](16-testing.md#агымдагы-ишти-күтүү)).

## Буйруктар

Буйрук -- кичинекей класс, `Event` классынын туунду классы, DN'де `cm*` буйругу болгон болсо, анын аты менен аталат.
Анда код жок; иштеткич -- ага жооп берген виджеттеги, анын аты менен snake case түрүндө аталган `on_*` методу.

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

Баскыч, меню пункту, баскыч тилкеси жана буйруктар палитрасы -- баары буйрукту фокустагы виджеттен жөнөтөт; иштеткичи
бар эң жакынкы виджет аны аткарат. Эч ким иштетпеген буйрук боз түстө көрсөтүлөт. Механизмди
[Окуялар, буйруктар жана баскычтар](05-events-commands-keys.md) барагынан караңыз.

## Буйрукту башынан аягына чейин кошуу

Мисал файл менеджерине Alt+Z баскычында *Панель > Selection size* пунктун кошот.

**1. Буйрук**, `navigator/widgets/manager/commands.py` ичинде (жана анын `__all__` тизмесинде):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. Иштеткич.** Аралашманын методу ишти баштайт да, дароо кайтат; иштеткич эч качан диалогду күтпөйт.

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

Бир саптык код анын ордуна белгилөөнүн `commands:` бөлүмүнө жазылса болот, `manager.nml` ичиндегилердин көбү
ошондой: `ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. Качан аткарылышы мүмкүн.** `refusal()` эмне үчүн мүмкүн эмес экенин же `""` кайтарат; меню пункту себепти
калкыма кеңеш катары көрсөтөт.

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. Баскыч жана меню пункту**, `manager.nml` ичинде: `keys:` ичинде бир сап жана *Панель* менюсунда бир пункт.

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

Пункт таблица байлаган баскычты көрсөтөт; `key='Alt-Z'` эч бир таблица байлабаган буйрук үчүн гана. Бүт тиркемеге
тиешелүү буйрук анын ордуна `Navigator.keys` жана `main_menu.nml` ичине жазылат.

**5. Кайра түзүү жана текшерүү:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

Буйруктун `keybindings.ini` ичиндеги сабы -- анын классынын snake case түрүндөгү аты, ошондуктан классты кайра
атоо колдонуучунун баскычты байлоосун да кайра атайт.

## Жөндөөлөр

Ар бир жөндөө -- жалпы `SETTINGS` ичиндеги [`Section`](../../reference/navigator/settings.md#section) бөлүмүнүн
талаасы. Маани реактивдүү: аны эффектте же байланыштырууда окуган код өзгөрүүгө ээрчийт.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

Белгилөөдө ага байланыштырыңыз: `visible: SETTINGS.editor.show_options`.

**Жөндөө кошуу** -- бөлүмгө [`Setting`](../../reference/navigator/settings.md#setting) жана аны окуган код кошуу.
Демейки маанинин тиби файлдын тексти кантип талданарын аныктайт; `doc` -- файлдагы комментарий жана жөндөө
барагындагы калкыма кеңеш.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

Андан кийин желекче үчүн анын аты барактын топ кортежинин (`BEHAVIOR`, `DISPLAY`) аягына, ал эми жазуусу жөндөө
барагынын `.nml` файлындагы ошол `CheckBoxes` виджетинин `items` тизмесинин аягына кошулат. Жаңы бөлүм `SECTIONS`
ичине да кошулат жана `Settings` ичинде аннотацияланат.

Өзгөртүү жана сактоо, жөндөө диалогунун OK баскычы кылгандай:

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

`save(section=...)` файлды кайра окуйт жана ошол бөлүмдү гана алмаштырат, ошондуктан башка жердеги кол менен
жасалган оңдоолор сакталып калат. Көп сактаган терезеден `navigator.settings.save_or_say(section, app)` колдонуңуз,
ал катаны бир жолу билдирет.

## Дисктер жана `Location`

Файлдар дискте, серверде, архивде же эс тутумда болушу мүмкүн.
[`Location`](../../reference/navigator/lib/drives/location.md#location) кайда экенин айтат; `drive_of()` ал үчүн
тапкан [диск](../../reference/navigator/lib/drives/base.md#drive) ошол жерде окуйт жана жазат. Каалаган дискте
иштөөгө арналган код `Location` алат жана ага эч качан `open()` же `os.*` чакырбайт.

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

Диск эмне кыла аларын жарыялайт; буйрукту сунуштоодон мурун сураңыз:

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

## Файл операциясын аткаруу

Файлдарды өзгөрткөн ар кандай нерсе үчүн эки эреже бар:

- **Циклден тышкары.** Иш агымда
  [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress) аркылуу аткарылат, ал
  иш узакка созулганда гана прогресс терезесин көрсөтөт. Агым менен цикл
  [`Job`](../../reference/navigator/lib/system/job.md#job) объектин бөлүшөт: жөнөкөй талаалар жана токтотуу желеги,
  эч качан виджет же реактивдүү абал эмес.
- **`file.*` хуктары аркылуу.** `before` сураңыз (плагин баш тартышы мүмкүн) жана `after` билдириңиз, болбосо
  коргоочу плагин айланып өтүлөт. Хуктар `navigator/lib/plugins/hooks.py` ичинде жарыяланган.

Иштеткич ишке киргизген, тандалган файлдарды кыскарткан `Manager` методу:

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

Өз хугу бар операция (көчүрүү, өчүрүү, mkdir, кайра атоо...) F7 кылгандай, `HOOKS.before(name, **payload)` жана
`HOOKS.fire(name, **payload)` түз колдонот:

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

Өз агымынан суроо бериши керек болгон воркер `navigator.lib.plugins.hooks.asker(job, origin)` колдонот, ал суроону
job аркылуу циклге жеткирет. Толугураак мисалдар -- узак иштеген көчүрүү жана өчүрүү жумуштары:
`navigator/lib/file_ops/filecopy.py` жана `fileerase.py`.

## Моделдер жана маалымат базасы

Navigator'дун таблицалары -- `navigator/models/` ичиндеги модель документтери, ар бири өз папкасында, каалаган
компонент сыяктуу курулат:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

Аларды класс аркылуу колдонуңуз; маалымат базасы `main()` ичинде ачылат, ар бир тест бош `:memory:` базасын алат.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

Суроолор тез, бирок баары бир дискке кайрылуу: иштеткичте аларды аз кылыңыз, көлөмдүү ишти агымда аткарыңыз.
[Маалымат базасы](12-database.md) моделдерди, суроолорду жана миграцияны карайт.
