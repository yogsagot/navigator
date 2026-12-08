<!-- source: c908dedc028d -->
# Navigator کے اندر

فائل منیجر ایک navkit ایپلیکیشن ہے جس کا روٹ ویجٹ (widget) ایک navml کمپوننٹ ہے۔ یہ صفحہ بتاتا ہے کہ چیزیں کہاں ہیں اور اکثر کی جانے والی تبدیلیوں سے گزرتا ہے: ایک کمانڈ، ایک ترتیب، ایک فائل آپریشن۔

## چیزیں کہاں ہیں

| پاتھ | کیا |
|---|---|
| `navigator/__main__.py` | `main()`، کمانڈ لائن، اور [`Navigator`](../../reference/navigator/__main__.md#navigator)، ایپلیکیشن |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell)، روٹ ویجٹ: کنسول، ڈیسک ٹاپ، مینو بار، کمانڈ لائن، کلیدی پٹی |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager)، دو پینلوں والی ونڈو، خصوصیت کے لحاظ سے مکسنز (mixins) میں تقسیم |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel)، فائلوں کی ایک فہرست |
| `navigator/commands.py`، `navigator/widgets/*/commands.py` | کمانڈز، ان ویجٹس کے ساتھ گروپ شدہ جو انہیں ہینڈل کرتے ہیں |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md)، `navigator.ini` کا ہر سیکشن |
| `navigator/lib/` | ماڈلز: ڈرائیوز، فائل آپریشنز، ناظر، ایڈیٹر، کنفیگریشن |
| `navigator/models/` | ڈیٹا بیس کے جدول، ہر ایک کا ایک ماڈل دستاویز |

**`navigator.__main__` سے کبھی ویجٹ امپورٹ نہ کریں۔** وہ ماڈیول پہلے ہی `__main__` کے طور پر لوڈ ہو چکا ہے، اور اسے نام سے امپورٹ کرنے سے ہر کلاس کی دوسری نقل بنتی ہے۔ ہر ویجٹ اس کے اپنے ماڈیول سے امپورٹ کریں:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## آغاز

`main()` ڈسک کو چھونے والا ہر کام اس ترتیب سے کرتا ہے، پھر ایپلیکیشن بناتا اور چلاتا ہے:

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

`Navigator.__init__` ڈسک کو نہیں چھوتا، اسی لیے ٹیسٹ اسے براہ راست بنا سکتا ہے۔ یہ `Shell` بناتا ہے، جو مینو بار، ڈیسک ٹاپ اور پہلا `Manager` بناتا ہے۔ پھر [`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start) محفوظ شدہ ڈیسک ٹاپ بحال کرتا ہے، ٹائمرز شروع کرتا ہے، اور آخر میں پلگ انز شروع کرتا ہے، ان کا انتظار کیے بغیر۔

ایپلیکیشن سے اہم آبجیکٹس ایک ایٹریبیوٹ کے فاصلے پر ہیں:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## پینل

ایک پینل ایک ڈائریکٹری دکھاتا ہے۔ اس کی جگہ [`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation) ہے، ایک `Location`، جو کسی بھی ڈرائیو کے لیے کام کرتی ہے؛ `Panel.path` وہی چیز مقامی `Path` کے طور پر ہے اور کسی دوسری ڈرائیو پر ایکسیپشن پھینکتا ہے۔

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

فہرست ایک تھریڈ پر پڑھی جاتی ہے۔ جو کوڈ پینل کو منتقل کرے اور پھر `items` پڑھے اسے پڑھائی کا انتظار کرنا چاہیے (ٹیسٹوں میں [`LISTED`](16-testing.md#تھریڈ-پر-کام-کا-انتظار))۔

## کمانڈز

کمانڈ ایک چھوٹی کلاس ہے، `Event` کی سب کلاس، جس کا نام DN کی `cm*` کمانڈ کے نام پر ہوتا ہے جہاں ایسی کمانڈ تھی۔ اس میں کوئی کوڈ نہیں ہوتا؛ ہینڈلر ایک `on_*` میتھڈ ہے جس کا نام snake case میں اسی کے نام پر ہوتا ہے، اس ویجٹ پر جو اس کا جواب دیتا ہے۔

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

کلید، مینو آئٹم، کلیدی پٹی اور کمانڈ پیلیٹ سب فوکس والے ویجٹ سے کمانڈ emit کرتے ہیں؛ ہینڈلر والا قریب ترین ویجٹ اسے چلاتا ہے۔ جس کمانڈ کو کوئی ہینڈل نہ کرے وہ خاکستری (غیر فعال) ہو جاتی ہے۔ طریقہ کار کے لیے [ایونٹس، کمانڈز اور کلیدیں](05-events-commands-keys.md) دیکھیں۔

## کمانڈ شامل کرنا، شروع سے آخر تک

مثال فائل منیجر میں Alt+Z پر *پینل > انتخاب کا سائز* شامل کرتی ہے۔

**1. کمانڈ**، `navigator/widgets/manager/commands.py` میں (اور اس کے `__all__` میں):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. ہینڈلر۔** مکسن کا ایک میتھڈ کام شروع کرتا ہے اور فوراً واپس آ جاتا ہے؛ ہینڈلر کبھی ڈائیلاگ باکس کا await نہیں کرتا۔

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

ایک لائن کا کام اس کے بجائے مارک اپ کے `commands:` سیکشن میں جا سکتا ہے، جیسے `manager.nml` کے زیادہ تر جاتے ہیں: `ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`۔

**3. یہ کب چل سکتی ہے۔** `refusal()` وجہ لوٹاتا ہے کہ کیوں نہیں، یا `""`؛ مینو آئٹم یہ وجہ اپنے ٹول ٹپ کے طور پر دکھاتا ہے۔

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. کلید اور مینو آئٹم**، `manager.nml` میں: `keys:` میں ایک لائن اور *پینل* مینو میں ایک اندراج۔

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

آئٹم وہ کلید دکھاتا ہے جو جدول بائنڈ کرتا ہے؛ `key='Alt-Z'` صرف ایسی کمانڈ کے لیے ہے جسے کوئی جدول بائنڈ نہیں کرتا۔ پوری ایپلیکیشن کی کمانڈ اس کے بجائے `Navigator.keys` اور `main_menu.nml` میں جاتی ہے۔

**5. دوبارہ جنریٹ کریں اور جانچیں:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

`keybindings.ini` میں کمانڈ کی لائن اس کی کلاس کا نام snake case میں ہے، اس لیے کلاس کا نام بدلنے سے صارف کی بندش کا نام بھی بدل جاتا ہے۔

## ترتیبات

ہر ترتیب مشترکہ `SETTINGS` پر ایک [`Section`](../../reference/navigator/settings.md#section) کا فیلڈ ہے۔ ویلیو ری ایکٹو ہے: جو کوڈ اسے کسی ایفیکٹ یا بائنڈنگ میں پڑھتا ہے وہ تبدیلی کی پیروی کرتا ہے۔

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

مارک اپ میں اس سے بائنڈ کریں: `visible: SETTINGS.editor.show_options`۔

**نئی ترتیب شامل کرنے** کا مطلب ہے سیکشن پر ایک [`Setting`](../../reference/navigator/settings.md#setting)، اسے پڑھنے والے کوڈ کے ساتھ۔ ڈیفالٹ کی قسم طے کرتی ہے کہ فائل کا متن کیسے پارس ہو؛ `doc` فائل میں تبصرہ اور سیٹ اپ صفحے پر ٹول ٹپ ہے۔

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

اس کے بعد چیک باکس کو صفحے کے گروپ ٹپل (`BEHAVIOR`، `DISPLAY`) کے آخر میں اپنا نام چاہیے، اور سیٹ اپ صفحے کی `.nml` میں اس `CheckBoxes` کے `items` کے آخر میں ایک عنوان۔ نیا سیکشن `SECTIONS` میں بھی شامل کیا جاتا ہے اور `Settings` پر annotate کیا جاتا ہے۔

تبدیل کرنا اور محفوظ کرنا، جیسے سیٹ اپ ڈائیلاگ باکس کا OK کرتا ہے:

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

`save(section=...)` فائل کو دوبارہ پڑھتا ہے اور صرف وہی سیکشن بدلتا ہے، اس لیے دوسری جگہوں پر ہاتھ سے کی گئی ترامیم باقی رہتی ہیں۔ جو ونڈو اکثر محفوظ کرتی ہے وہاں سے `navigator.settings.save_or_say(section, app)` استعمال کریں، جو ناکامی کی اطلاع ایک بار دیتا ہے۔

## ڈرائیوز اور `Location`

فائلیں ڈسک پر، سرور پر، آرکائیو میں یا میموری میں ہو سکتی ہیں۔ ایک [`Location`](../../reference/navigator/lib/drives/location.md#location) بتاتی ہے کہ کہاں؛ جو [ڈرائیو](../../reference/navigator/lib/drives/base.md#drive) `drive_of()` اس کے لیے ڈھونڈتا ہے وہ وہاں پڑھتی اور لکھتی ہے۔ جو کوڈ کسی بھی ڈرائیو پر کام کرنے کے لیے ہو وہ `Location` لیتا ہے اور اس پر کبھی `open()` یا `os.*` کال نہیں کرتا۔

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

ڈرائیو بتاتی ہے کہ وہ کیا کر سکتی ہے؛ کمانڈ پیش کرنے سے پہلے پوچھیں:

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

## فائل آپریشن کرنا

فائلیں بدلنے والی ہر چیز پر دو قواعد لاگو ہوتے ہیں:

- **لوپ سے باہر۔** کام [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress) کے ذریعے ایک تھریڈ پر چلتا ہے، جو پیش رفت کا باکس صرف تب دکھاتا ہے جب کام دیر لے۔ تھریڈ اور لوپ ایک [`Job`](../../reference/navigator/lib/system/job.md#job) شیئر کرتے ہیں: سادہ فیلڈز اور ایک رکنے کا فلیگ، کبھی کوئی ویجٹ یا ری ایکٹو اسٹیٹ نہیں۔
- **`file.*` ہُکس کے ذریعے۔** `before` سے پوچھیں (پلگ ان انکار کر سکتا ہے) اور `after` کو بتائیں، ورنہ حفاظتی پلگ ان نظر انداز ہو جاتا ہے۔ ہُکس `navigator/lib/plugins/hooks.py` میں declare کیے گئے ہیں۔

ہینڈلر کے ذریعے spawn کیا گیا Manager کا ایک میتھڈ، جو منتخب فائلوں کو truncate کرتا ہے:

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

جس آپریشن کا اپنا ہُک ہو (کاپی، حذف، mkdir، نام بدلنا...) وہ `HOOKS.before(name, **payload)` اور `HOOKS.fire(name, **payload)` براہ راست استعمال کرتا ہے، جیسے F7 کرتا ہے:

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

جس ورکر کو اپنے تھریڈ سے سوال پوچھنا ہو وہ `navigator.lib.plugins.hooks.asker(job, origin)` استعمال کرتا ہے، جو سوال job کے ذریعے لوپ تک پہنچاتا ہے۔ دیر تک چلنے والے کاپی اور حذف کے jobs زیادہ مکمل مثالیں ہیں: `navigator/lib/file_ops/filecopy.py` اور `fileerase.py`۔

## ماڈلز اور ڈیٹا بیس

Navigator کے جدول `navigator/models/` کے تحت ماڈل دستاویزات ہیں، ہر ایک کی اپنی ڈائریکٹری، اور کسی بھی کمپوننٹ کی طرح بنائے جاتے ہیں:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

انہیں کلاس کے ذریعے استعمال کریں؛ ڈیٹا بیس `main()` میں کھولا جاتا ہے، اور ہر ٹیسٹ کو ایک خالی `:memory:` ڈیٹا بیس ملتا ہے۔

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

کوئریز تیز ہیں لیکن پھر بھی ڈسک تک رسائی ہیں: ہینڈلر سے انہیں کم رکھیں، اور بڑا کام تھریڈ پر کریں۔ [ڈیٹا بیس](12-database.md) ماڈلز، کوئریز اور مائیگریشن کا احاطہ کرتا ہے۔
