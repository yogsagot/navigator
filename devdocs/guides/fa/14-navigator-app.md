<!-- source: c908dedc028d -->
# درون Navigator

مدیر فایل یک برنامهٔ navkit است که ویجت ریشه‌اش یک مؤلفهٔ navml است. این صفحه نشان می‌دهد هر چیز کجاست و
تغییرهایی را که بیش از همه انجام می‌شوند گام به گام پیش می‌برد: یک فرمان، یک تنظیم، یک عملیات فایل.

## هر چیز کجاست

| مسیر | چه چیزی |
|---|---|
| `navigator/__main__.py` | `main()`، خط فرمان، و [`Navigator`](../../reference/navigator/__main__.md#navigator)، خود برنامه |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell)، ویجت ریشه: کنسول، میزکار، نوار منو، خط فرمان، نوار کلیدها |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager)، پنجرهٔ دوپنلی، که بر پایهٔ قابلیت‌ها به میکسین‌ها تقسیم شده |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel)، یک فهرست فایل |
| `navigator/commands.py`، `navigator/widgets/*/commands.py` | فرمان‌ها، کنار ویجت‌هایی که آن‌ها را می‌گردانند |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md)، همهٔ بخش‌های `navigator.ini` |
| `navigator/lib/` | مدل‌ها: درایوها، عملیات فایل، نمایشگر، ویرایشگر، پیکربندی |
| `navigator/models/` | جدول‌های پایگاه داده، هر کدام یک سند مدل |

**هرگز ویجتی را از `navigator.__main__` وارد نکنید.** آن ماژول پیش‌تر با نام `__main__` بارگذاری شده است، و وارد کردن
آن با نامش نسخهٔ دومی از هر کلاس می‌سازد. هر ویجت را از ماژول خودش وارد کنید:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## راه‌اندازی

`main()` هر کاری را که به دیسک دست می‌زند، به این ترتیب انجام می‌دهد، سپس برنامه را می‌سازد و اجرا می‌کند:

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

`Navigator.__init__` به هیچ دیسکی دست نمی‌زند، و برای همین یک آزمون می‌تواند آن را مستقیم بسازد. این متد `Shell` را
می‌سازد، که نوار منو، میزکار و نخستین `Manager` را می‌سازد. سپس
[`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start) میزکار ذخیره‌شده را بازمی‌گرداند،
زمان‌سنج‌ها را راه می‌اندازد، و در آخر افزونه‌ها را بی‌آنکه منتظرشان بماند آغاز می‌کند.

از برنامه، شیءهای اصلی تنها یک صفت (attribute) فاصله دارند:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## پنل‌ها

یک پنل یک پوشه را نشان می‌دهد. جای آن
[`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation) است، یک `Location`، که برای
هر درایوی کار می‌کند؛ `Panel.path` همان جا به صورت یک `Path` محلی است و روی هر درایو دیگری استثنا پرتاب می‌کند.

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

فهرست در یک رشته (thread) خوانده می‌شود. کدی که پنلی را جابه‌جا می‌کند و سپس `items` را می‌خواند باید منتظر خواندن
بماند (در آزمون‌ها، [`LISTED`](16-testing.md#انتظار-برای-کار-در-یک-رشته)).

## فرمان‌ها

یک فرمان کلاسی کوچک است، یک زیرکلاس `Event`، که هر جا فرمان `cm*` متناظری در DN بوده به نام آن نامیده می‌شود. هیچ
کدی با خود ندارد؛ گرداننده یک متد `on_*` است که به نام فرمان با حروف کوچک و زیرخط (snake case) نامیده می‌شود، روی
ویجتی که به آن پاسخ می‌دهد.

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

کلید، گزینهٔ منو، نوار کلیدها و پالت فرمان‌ها همگی فرمان را از ویجت دارای فوکوس می‌فرستند؛ نزدیک‌ترین ویجتی که
گرداننده دارد آن را اجرا می‌کند. فرمانی که هیچ کس آن را نمی‌گرداند خاکستری می‌شود. برای سازوکار آن،
[رویدادها، فرمان‌ها و کلیدها](05-events-commands-keys.md) را ببینید.

## افزودن یک فرمان، از ابتدا تا انتها

این مثال *پنل > اندازهٔ انتخاب* را با Alt+Z به مدیر فایل می‌افزاید.

**1. فرمان**، در `navigator/widgets/manager/commands.py` (و `__all__` آن):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. گرداننده.** یک متد میکسین کار را آغاز می‌کند و بی‌درنگ برمی‌گردد؛ گرداننده هرگز منتظر یک کادر گفتگو نمی‌ماند.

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

یک کار یک‌خطی می‌تواند به جای آن در بخش `commands:` نشانه‌گذاری برود، همان‌گونه که بیشتر فرمان‌های `manager.nml`
چنین‌اند: `ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. چه وقت می‌تواند اجرا شود.** `refusal()` دلیل نتوانستن را برمی‌گرداند، یا `""`؛ گزینهٔ منو دلیل را به صورت
راهنمای ابزار نشان می‌دهد.

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. کلید و گزینهٔ منو**، در `manager.nml`: یک خط در `keys:` و یک مدخل در منوی پنل.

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

گزینه کلیدی را نشان می‌دهد که جدول کلیدها پیوند می‌دهد؛ `key='Alt-Z'` تنها برای فرمانی است که هیچ جدولی آن را
پیوند نمی‌دهد. فرمانی برای کل برنامه به جای آن در `Navigator.keys` و `main_menu.nml` می‌رود.

**5. بازتولید و بررسی:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

خط فرمان در `keybindings.ini` نام کلاس آن با حروف کوچک و زیرخط است، پس تغییر نام کلاس، کلید میانبر کاربر را هم
تغییر نام می‌دهد.

## تنظیمات

هر تنظیم یک فیلد از یک [`Section`](../../reference/navigator/settings.md#section) روی `SETTINGS` مشترک است. مقدار
واکنشی است: کدی که آن را در یک اثر (effect) یا یک پیوند می‌خواند از تغییر آن پیروی می‌کند.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

در نشانه‌گذاری، به آن پیوند دهید: `visible: SETTINGS.editor.show_options`.

**افزودن یک تنظیم** یعنی یک [`Setting`](../../reference/navigator/settings.md#setting) روی بخش، همراه با کدی که آن را
می‌خواند. نوع مقدار پیش‌فرض تعیین می‌کند متن فایل چگونه تجزیه شود؛ `doc` توضیح در فایل و راهنمای ابزار در صفحهٔ
تنظیم است.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

آنگاه یک جعبهٔ انتخاب به نامش در انتهای تاپل گروه صفحه (`BEHAVIOR`، `DISPLAY`) و به یک عنوان در انتهای `items` آن
`CheckBoxes` در `.nml` صفحهٔ تنظیم نیاز دارد. یک بخش تازه همچنین به `SECTIONS` افزوده می‌شود و روی `Settings`
حاشیه‌نویسی نوع (annotation) می‌گیرد.

تغییر دادن و ذخیره کردن، همان‌گونه که دکمهٔ OK یک کادر تنظیم انجام می‌دهد:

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

`save(section=...)` فایل را دوباره می‌خواند و تنها همان بخش را جایگزین می‌کند، پس ویرایش‌های دستی در جاهای دیگر
می‌مانند. از پنجره‌ای که زیاد ذخیره می‌کند، `navigator.settings.save_or_say(section, app)` را به کار ببرید، که
شکست را یک بار گزارش می‌کند.

## درایوها و `Location`

فایل‌ها ممکن است روی دیسک، روی یک سرور، در یک بایگانی یا در حافظه باشند. یک
[`Location`](../../reference/navigator/lib/drives/location.md#location) می‌گوید کجا؛
[درایوی](../../reference/navigator/lib/drives/base.md#drive) که `drive_of()` برای آن پیدا می‌کند آنجا می‌خواند و
می‌نویسد. کدی که قرار است روی هر درایوی کار کند یک `Location` می‌گیرد و هرگز `open()` یا `os.*` را روی آن فراخوانی
نمی‌کند.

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

یک درایو اعلام می‌کند چه کارهایی می‌تواند انجام دهد؛ پیش از پیشنهاد یک فرمان بپرسید:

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

## انجام یک عملیات فایل

دو قاعده برای هر چیزی که فایل‌ها را تغییر می‌دهد برقرار است:

- **بیرون از حلقه.** کار در یک رشته از راه
  [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress) اجرا می‌شود، که تنها اگر
  کار طول بکشد کادر پیشرفت نشان می‌دهد. رشته و حلقه یک [`Job`](../../reference/navigator/lib/system/job.md#job) را با
  هم شریک‌اند: فیلدهای ساده و یک پرچم توقف، هرگز یک ویجت یا حالت واکنشی.
- **از راه هوک‌های `file.*`.** با `before` بپرسید (افزونه‌ای ممکن است نپذیرد) و با `after` خبر دهید، وگرنه افزونهٔ
  نگهبان دور زده می‌شود. هوک‌ها در `navigator/lib/plugins/hooks.py` اعلام شده‌اند.

یک متد `Manager` که گرداننده‌ای آن را راه انداخته و فایل‌های انتخاب‌شده را کوتاه (truncate) می‌کند:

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

عملیاتی که هوک خودش را دارد (کپی، حذف، mkdir، تغییر نام...) مستقیم `HOOKS.before(name, **payload)` و
`HOOKS.fire(name, **payload)` را به کار می‌برد، همان‌گونه که F7 می‌کند:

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

کارگری (worker) که باید از رشتهٔ خودش چیزی بپرسد `navigator.lib.plugins.hooks.asker(job, origin)` را به کار می‌برد،
که پرسش را از راه job به حلقه می‌رساند. کارهای طولانی کپی و حذف نمونه‌های کامل‌ترند:
`navigator/lib/file_ops/filecopy.py` و `fileerase.py`.

## مدل‌ها و پایگاه داده

جدول‌های Navigator سندهای مدل زیر `navigator/models/` هستند، هر کدام در یک پوشه، و مانند هر مؤلفهٔ دیگری ساخته
می‌شوند:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

آن‌ها را از راه کلاس به کار ببرید؛ پایگاه داده در `main()` باز می‌شود، و هر آزمون یک پایگاه دادهٔ خالی `:memory:`
می‌گیرد.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

پرس‌وجوها سریع‌اند ولی همچنان دسترسی به دیسک‌اند: از یک گرداننده، کم نگهشان دارید، و کار انبوه را در یک رشته انجام
دهید. [پایگاه داده](12-database.md) مدل‌ها، پرس‌وجوها و مهاجرت را شرح می‌دهد.
