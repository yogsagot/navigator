<!-- source: c908dedc028d -->
# Navigator-ի ներսում

Ֆայլերի կառավարիչը navkit հավելված է, որի արմատային վիջեթը navml բաղադրիչ է։ Այս էջը ցույց է տալիս, թե որտեղ ինչ
կա, և քայլ առ քայլ անցնում է ամենահաճախ կատարվող փոփոխությունների միջով՝ հրաման, կարգավորում, ֆայլային գործողություն։

## Որտեղ ինչ կա

| Ուղի | Ինչ |
|---|---|
| `navigator/__main__.py` | `main()` ֆունկցիան, հրամանի տողը և [`Navigator`](../../reference/navigator/__main__.md#navigator) հավելվածը |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell), արմատային վիջեթը՝ կոնսոլ, աշխատասեղան, մենյուի գոտի, հրամանի տող, ստեղների գոտի |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), երկվահանակային պատուհանը, ըստ գործառույթների բաժանված mixin դասերի |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel), ֆայլերի մեկ ցուցակ |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | հրամանները՝ խմբավորված դրանք մշակող վիջեթների հետ |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md), `navigator.ini` ֆայլի բոլոր բաժինները |
| `navigator/lib/` | մոդելները՝ սկավառակներ, ֆայլային գործողություններ, դիտիչ, խմբագրիչ, կազմաձևում |
| `navigator/models/` | տվյալների բազայի աղյուսակները, յուրաքանչյուրը՝ մեկ մոդելի փաստաթուղթ |

**Երբեք մի ներմուծեք վիջեթ `navigator.__main__` մոդուլից։** Այդ մոդուլն արդեն բեռնված է որպես `__main__`, և այն
անունով ներմուծելը ստեղծում է յուրաքանչյուր դասի երկրորդ պատճենը։ Յուրաքանչյուր վիջեթ ներմուծեք իր սեփական մոդուլից.

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## Գործարկում

`main()` ֆունկցիան կատարում է սկավառակին դիպչող ամեն ինչ՝ այս հերթականությամբ, հետո կառուցում է հավելվածը և
գործարկում այն.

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

`Navigator.__init__` մեթոդը սկավառակին չի դիպչում, ուստի թեստը կարող է այն ուղղակիորեն կառուցել։ Այն ստեղծում է
`Shell` վիջեթը, որն էլ ստեղծում է մենյուի գոտին, աշխատասեղանը և առաջին `Manager` պատուհանը։ Այնուհետև
[`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start) մեթոդը վերականգնում է պահպանված
աշխատասեղանը, գործարկում է ժամաչափերը և վերջում գործարկում հավելումները՝ առանց դրանց սպասելու։

Հավելվածից հիմնական օբյեկտները մեկ ատրիբուտի հեռավորության վրա են.

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## Վահանակներ

Վահանակը ցույց է տալիս մեկ թղթապանակ։ Դրա տեղը
[`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation) հատկությունն է, որը
`Location` է և աշխատում է ցանկացած սկավառակի համար. `Panel.path` հատկությունը նույնն է՝ որպես տեղային `Path`, և
ցանկացած այլ սկավառակի վրա բացառություն է նետում։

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

Ցուցակը կարդացվում է առանձին հոսքում։ Կոդը, որը տեղափոխում է վահանակը և հետո կարդում `items` հատկությունը, պետք է
սպասի ընթերցմանը (թեստերում՝ [`LISTED`](16-testing.md#հոսքում-կատարվող-աշխատանքի-սպասումը))։

## Հրամաններ

Հրամանը փոքր դաս է՝ `Event` դասի ենթադաս, որն անվանված է DN-ի համապատասխան `cm*` հրամանի անունով, եթե այդպիսին կար։
Այն կոդ չի պարունակում. մշակիչը `on_*` մեթոդ է, որն անվանված է հրամանի անունով snake case գրելաձևով, այն վիջեթի
վրա, որը պատասխանում է դրան։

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

Ստեղնը, մենյուի կետը, ստեղների գոտին և հրամանների պալիտրան բոլորը հրամանն ուղարկում են ֆոկուսում գտնվող վիջեթից.
այն կատարում է մշակիչ ունեցող ամենամոտ վիջեթը։ Հրամանը, որը ոչ ոք չի մշակում, մոխրագույն է դառնում։ Մեխանիզմը
նկարագրված է [Իրադարձություններ, հրամաններ և ստեղներ](05-events-commands-keys.md) էջում։

## Հրամանի ավելացում՝ սկզբից մինչև վերջ

Օրինակը ֆայլերի կառավարչին ավելացնում է *Վահանակ > Ընտրության չափ* կետը Alt+Z ստեղնով։

**1. Հրամանը**՝ `navigator/widgets/manager/commands.py` ֆայլում (և դրա `__all__` ցուցակում).

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. Մշակիչը։** mixin դասի մեթոդը սկսում է աշխատանքը և անմիջապես վերադառնում. մշակիչը երբեք չի սպասում
երկխոսության պատուհանին։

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

Մեկ տողանոց մշակիչը կարող է փոխարենը գրվել նշագրման `commands:` բաժնում, ինչպես `manager.nml` ֆայլի մշակիչների
մեծ մասը. `ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`։

**3. Երբ կարող է կատարվել։** `refusal()` մեթոդը վերադարձնում է պատճառը, թե ինչու ոչ, կամ `""`. մենյուի կետը
պատճառը ցույց է տալիս որպես իր հուշում։

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. Ստեղնը և մենյուի կետը**՝ `manager.nml` ֆայլում. մեկ տող `keys:` բաժնում և մեկ կետ *Վահանակ* մենյուում։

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

Կետը ցույց է տալիս այն ստեղնը, որը կցում է աղյուսակը. `key='Alt-Z'` միայն այն հրամանի համար է, որը ոչ մի աղյուսակ
չի կցում։ Ամբողջ հավելվածի հրամանը փոխարենը գնում է `Navigator.keys` և `main_menu.nml`։

**5. Վերագեներացրեք և ստուգեք.**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

Հրամանի տողը `keybindings.ini` ֆայլում դրա դասի անունն է snake case գրելաձևով, ուստի դասը վերանվանելը վերանվանում
է նաև օգտատիրոջ կցումը։

## Կարգավորումներ

Յուրաքանչյուր կարգավորում ընդհանուր `SETTINGS` օբյեկտի վրա գտնվող
[`Section`](../../reference/navigator/settings.md#section) բաժնի դաշտ է։ Արժեքը ռեակտիվ է. այն կոդը, որը կարդում է
այն էֆեկտում կամ կապումում, հետևում է փոփոխությանը։

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

Նշագրման մեջ կապեք դրան. `visible: SETTINGS.editor.show_options`։

**Նոր կարգավորում ավելացնելը** նշանակում է բաժնի վրա [`Setting`](../../reference/navigator/settings.md#setting)
դաշտ՝ այն կարդացող կոդի հետ միասին։ Լռելյայն արժեքի տիպը որոշում է, թե ինչպես է վերլուծվում ֆայլի տեքստը. `doc`
արգումենտը ֆայլում մեկնաբանությունն է և կարգավորումների էջի հուշումը։

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

Այնուհետև նշատուփին անհրաժեշտ է իր անունը էջի խմբի tuple-ի վերջում (`BEHAVIOR`, `DISPLAY`) և մակագրություն այդ
`CheckBoxes` տարրի `items` ցուցակի վերջում՝ կարգավորումների էջի `.nml` ֆայլում։ Նոր բաժինը նաև ավելացվում է
`SECTIONS` ցուցակին և նշվում որպես անոտացիա `Settings` դասում։

Փոփոխելը և պահպանելը, ինչպես անում է կարգավորումների պատուհանի OK կոճակը.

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

`save(section=...)` կանչը նորից կարդում է ֆայլը և փոխարինում միայն այդ բաժինը, ուստի ձեռքով արված խմբագրումները
այլ տեղերում պահպանվում են։ Հաճախակի պահպանող պատուհանից օգտագործեք `navigator.settings.save_or_say(section, app)`
ֆունկցիան, որը ձախողման մասին հայտնում է մեկ անգամ։

## Սկավառակներ և `Location`

Ֆայլերը կարող են լինել սկավառակի վրա, սերվերի վրա, արխիվում կամ հիշողության մեջ։
[`Location`](../../reference/navigator/lib/drives/location.md#location) օբյեկտն ասում է, թե որտեղ. այն
[սկավառակը](../../reference/navigator/lib/drives/base.md#drive), որը `drive_of()` ֆունկցիան գտնում է դրա համար,
կարդում և գրում է այնտեղ։ Ցանկացած սկավառակի վրա աշխատելու համար նախատեսված կոդը ստանում է `Location` և երբեք դրա
վրա չի կանչում `open()` կամ `os.*`։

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

Սկավառակը հայտարարում է, թե ինչ կարող է անել. հարցրեք նախքան հրաման առաջարկելը.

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

## Ֆայլային գործողության կատարումը

Ֆայլերը փոփոխող ամեն ինչի համար գործում են երկու կանոն.

- **Ցիկլից դուրս։** Աշխատանքը կատարվում է առանձին հոսքում
  [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress) ֆունկցիայի միջոցով, որը
  առաջընթացի պատուհան է ցույց տալիս միայն երկար տևելու դեպքում։ Հոսքը և ցիկլը կիսում են
  [`Job`](../../reference/navigator/lib/system/job.md#job) օբյեկտը՝ պարզ դաշտեր և կանգառի դրոշակ, երբեք վիջեթ կամ
  ռեակտիվ վիճակ։
- **`file.*` հուկերի միջոցով։** Հարցրեք `before` փուլում (հավելումը կարող է մերժել) և տեղեկացրեք `after` փուլում,
  այլապես պաշտպանող հավելումը շրջանցվում է։ Հուկերը հայտարարված են `navigator/lib/plugins/hooks.py` ֆայլում։

`Manager` դասի մեթոդ, որը գործարկվում է մշակիչից և կրճատում է ընտրված ֆայլերը մինչև զրո չափ.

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

Սեփական հուկ ունեցող գործողությունը (պատճենում, ջնջում, mkdir, վերանվանում...) ուղղակիորեն օգտագործում է
`HOOKS.before(name, **payload)` և `HOOKS.fire(name, **payload)`, ինչպես անում է F7-ը.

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

Աշխատող հոսքը, որը պետք է հարց տա իր հոսքից, օգտագործում է `navigator.lib.plugins.hooks.asker(job, origin)`
ֆունկցիան, որը հարցը հանձնում է ցիկլին job օբյեկտի միջոցով։ Երկար տևող պատճենման և ջնջման աշխատանքներն ավելի
ամբողջական օրինակներ են. `navigator/lib/file_ops/filecopy.py` և `fileerase.py`։

## Մոդելներ և տվյալների բազա

Navigator-ի աղյուսակները մոդելի փաստաթղթեր են `navigator/models/` թղթապանակում, յուրաքանչյուրը՝ մեկ թղթապանակում,
կառուցված ինչպես ցանկացած բաղադրիչ.

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

Օգտագործեք դրանք դասի միջոցով. տվյալների բազան բացվում է `main()` ֆունկցիայում, և յուրաքանչյուր թեստ ստանում է
դատարկ `:memory:` բազա։

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

Հարցումներն արագ են, բայց այնուամենայնիվ սկավառակի հասանելիություն են. մշակիչից դրանք քիչ պահեք, իսկ զանգվածային
աշխատանքը կատարեք առանձին հոսքում։ [Տվյալների բազան](12-database.md) էջը նկարագրում է մոդելները, հարցումները և
միգրացիան։
