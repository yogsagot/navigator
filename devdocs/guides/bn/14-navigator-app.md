<!-- source: c908dedc028d -->
# Navigator-এর ভেতরে

ফাইল ম্যানেজারটি একটি navkit অ্যাপ্লিকেশন, যার রুট উইজেট একটি navml কম্পোনেন্ট। এই পাতা দেখায় কোন জিনিস কোথায় আছে, এবং সবচেয়ে বেশি করা পরিবর্তনগুলো ধাপে ধাপে দেখায়: একটি কমান্ড, একটি সেটিং, একটি ফাইল অপারেশন।

## কোন জিনিস কোথায়

| পাথ | কী |
|---|---|
| `navigator/__main__.py` | `main()`, কমান্ড লাইন, এবং [`Navigator`](../../reference/navigator/__main__.md#navigator), অ্যাপ্লিকেশনটি |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell), রুট উইজেট: কনসোল, ডেস্কটপ, মেনু বার, কমান্ড লাইন, কী বার |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), দুই প্যানেলের উইন্ডো, বৈশিষ্ট্য অনুযায়ী মিক্সিনে ভাগ করা |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel), একটি ফাইল তালিকা |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | কমান্ডগুলো, যে উইজেটগুলো সেগুলো হ্যান্ডল করে তাদের সাথে গুচ্ছবদ্ধ |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md), `navigator.ini`-এর প্রতিটি সেকশন |
| `navigator/lib/` | মডেলগুলো: ড্রাইভ, ফাইল অপারেশন, দর্শক, সম্পাদক, কনফিগারেশন |
| `navigator/models/` | ডেটাবেসের টেবিলগুলো, প্রতিটির একটি মডেল ডকুমেন্ট |

**কখনো `navigator.__main__` থেকে কোনো উইজেট ইমপোর্ট করবেন না।** ওই মডিউল আগেই `__main__` হিসেবে লোড হয়ে আছে, এবং নাম ধরে সেটি ইমপোর্ট করলে প্রতিটি ক্লাসের দ্বিতীয় একটি কপি তৈরি হয়। প্রতিটি উইজেট তার নিজের মডিউল থেকে ইমপোর্ট করুন:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## চালু হওয়া

`main()` ডিস্ক ছোঁয় এমন সব কাজ এই ক্রমে করে, তারপর অ্যাপ্লিকেশন তৈরি করে চালায়:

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

`Navigator.__init__` কোনো ডিস্ক ছোঁয় না, সেজন্যই একটি টেস্ট সরাসরি একটি তৈরি করতে পারে। এটি `Shell` তৈরি করে, যা মেনু বার, ডেস্কটপ ও প্রথম `Manager` তৈরি করে। এরপর [`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start) একটি সংরক্ষিত ডেস্কটপ ফিরিয়ে আনে, টাইমারগুলো চালু করে, এবং সবশেষে প্লাগইনগুলো চালু করে, সেগুলোর জন্য অপেক্ষা না করে।

অ্যাপ্লিকেশন থেকে প্রধান অবজেক্টগুলো এক অ্যাট্রিবিউট দূরে:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## প্যানেল

একটি প্যানেল একটি ডিরেক্টরি দেখায়। এর অবস্থান [`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation), একটি `Location`, যা যেকোনো ড্রাইভে কাজ করে; `Panel.path` একই জিনিস একটি লোকাল `Path` হিসেবে, এবং অন্য যেকোনো ড্রাইভে এটি exception তোলে।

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

তালিকাটি একটি থ্রেডে পড়া হয়। যে কোড একটি প্যানেল সরিয়ে তারপর `items` পড়ে, তাকে পড়া শেষ হওয়ার জন্য অপেক্ষা করতে হবে (টেস্টে, [`LISTED`](16-testing.md#থ্রেডে-চলা-কাজের-জন্য-অপেক্ষা))।

## কমান্ড

একটি কমান্ড একটি ছোট ক্লাস, একটি `Event` সাবক্লাস, যার নাম DN-এর `cm*` কমান্ডের নামে রাখা হয় যেখানে তেমন একটি ছিল। এতে কোনো কোড থাকে না; হ্যান্ডলার হলো snake case-এ তার নামে রাখা একটি `on_*` মেথড, যে উইজেট এর উত্তর দেয় তার উপর।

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

একটি কী, একটি মেনু আইটেম, কী বার ও কমান্ড প্যালেট সবাই ফোকাস থাকা উইজেট থেকে কমান্ডটি পাঠায়; হ্যান্ডলার আছে এমন নিকটতম উইজেট সেটি চালায়। যে কমান্ড কেউ হ্যান্ডল করে না সেটি ধূসর দেখায়। পদ্ধতিটি জানতে [ইভেন্ট, কমান্ড ও কী](05-events-commands-keys.md) দেখুন।

## একটি কমান্ড যোগ করা, শুরু থেকে শেষ

উদাহরণটি ফাইল ম্যানেজারে Alt+Z-এ *প্যানেল > নির্বাচনের আকার* যোগ করে।

**1. কমান্ড**, `navigator/widgets/manager/commands.py`-এ (এবং তার `__all__`-এ):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. হ্যান্ডলার।** একটি মিক্সিন মেথড কাজটি শুরু করে এবং সাথে সাথে ফিরে আসে; হ্যান্ডলার কখনো কোনো ডায়ালগের জন্য await করে না।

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

এক লাইনের কাজ এর বদলে মার্কআপের `commands:` সেকশনে যেতে পারে, যেমন `manager.nml`-এর বেশিরভাগই যায়: `ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`।

**3. কখন এটি চলতে পারে।** `refusal()` কেন নয় তা ফেরত দেয়, অথবা `""`; একটি মেনু আইটেম কারণটি তার টুলটিপ হিসেবে দেখায়।

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. কী ও মেনু আইটেম**, `manager.nml`-এ: `keys:`-এ একটি লাইন এবং প্যানেল মেনুতে একটি আইটেম।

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

আইটেমটি টেবিল যে কী বাইন্ড করে সেটি দেখায়; `key='Alt-Z'` কেবল এমন কমান্ডের জন্য যাকে কোনো টেবিল বাইন্ড করে না। পুরো অ্যাপ্লিকেশনের একটি কমান্ড এর বদলে `Navigator.keys` ও `main_menu.nml`-এ যায়।

**5. আবার জেনারেট করুন ও যাচাই করুন:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

`keybindings.ini`-এ কমান্ডের লাইন হলো snake case-এ তার ক্লাসের নাম, তাই ক্লাসের নাম বদলালে ব্যবহারকারীর বাইন্ডিংয়ের নামও বদলে যায়।

## সেটিংস

প্রতিটি সেটিং ভাগ করা `SETTINGS`-এর উপর একটি [`Section`](../../reference/navigator/settings.md#section)-এর একটি ফিল্ড। একটি মান রিঅ্যাক্টিভ: যে কোড এটি একটি ইফেক্ট বা বাইন্ডিংয়ে পড়ে, সেটি পরিবর্তন অনুসরণ করে।

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

মার্কআপে এতে বাইন্ড করুন: `visible: SETTINGS.editor.show_options`।

**একটি যোগ করা** মানে সেকশনে একটি [`Setting`](../../reference/navigator/settings.md#setting), সাথে যে কোড এটি পড়ে। ডিফল্টের টাইপ ঠিক করে ফাইলের লেখা কীভাবে পার্স হবে; `doc` হলো ফাইলের মন্তব্য এবং সেটআপ পাতার টুলটিপ।

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

এরপর একটি চেক বক্সের দরকার পাতার গ্রুপ টাপলের (`BEHAVIOR`, `DISPLAY`) শেষে তার নাম, এবং সেটআপ পাতার `.nml`-এ ওই `CheckBoxes`-এর `items`-এর শেষে একটি ক্যাপশন। একটি নতুন সেকশন `SECTIONS`-এও যোগ করা হয় এবং `Settings`-এ অ্যানোটেট করা হয়।

পরিবর্তন ও সংরক্ষণ, যেমন একটি সেটআপ ডায়ালগ বক্সের OK করে:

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

`save(section=...)` ফাইলটি আবার পড়ে এবং কেবল ওই সেকশনটি বদলায়, তাই অন্য জায়গায় হাতে করা সম্পাদনা টিকে থাকে। যে উইন্ডো প্রায়ই সংরক্ষণ করে, সেখান থেকে `navigator.settings.save_or_say(section, app)` ব্যবহার করুন, যা একটি ব্যর্থতা একবার জানায়।

## ড্রাইভ ও `Location`

ফাইল থাকতে পারে ডিস্কে, একটি সার্ভারে, একটি আর্কাইভে বা মেমরিতে। একটি [`Location`](../../reference/navigator/lib/drives/location.md#location) বলে কোথায়; `drive_of()` এর জন্য যে [ড্রাইভ](../../reference/navigator/lib/drives/base.md#drive) খুঁজে পায়, সেটি সেখানে পড়ে ও লেখে। যে কোড যেকোনো ড্রাইভে কাজ করার জন্য, সেটি একটি `Location` নেয় এবং তার উপর কখনো `open()` বা `os.*` ডাকে না।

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

একটি ড্রাইভ জানিয়ে দেয় সে কী করতে পারে; কোনো কমান্ড দেওয়ার আগে জিজ্ঞেস করুন:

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

## একটি ফাইল অপারেশন করা

ফাইল বদলায় এমন যেকোনো কিছুর জন্য দুটি নিয়ম খাটে:

- **লুপের বাইরে।** কাজটি একটি থ্রেডে চলে [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress) দিয়ে, যা কেবল বেশি সময় লাগলে একটি অগ্রগতি বক্স দেখায়। থ্রেড ও লুপ একটি [`Job`](../../reference/navigator/lib/system/job.md#job) ভাগ করে: সাধারণ ফিল্ড ও একটি থামার ফ্ল্যাগ, কখনো কোনো উইজেট বা রিঅ্যাক্টিভ অবস্থা নয়।
- **`file.*` হুকের মধ্য দিয়ে।** `before`-কে জিজ্ঞেস করুন (একটি প্লাগইন প্রত্যাখ্যান করতে পারে) এবং `after`-কে জানান, নইলে একটি পাহারাদার প্লাগইন এড়িয়ে যাওয়া হয়। হুকগুলো `navigator/lib/plugins/hooks.py`-এ ঘোষিত।

একটি হ্যান্ডলারের spawn করা একটি Manager মেথড, যা নির্বাচিত ফাইলগুলো ছেঁটে শূন্য করে (truncate):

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

যে অপারেশনের নিজস্ব হুক আছে (কপি, মুছে ফেলা, mkdir, নাম বদল...) সেটি সরাসরি `HOOKS.before(name, **payload)` ও `HOOKS.fire(name, **payload)` ব্যবহার করে, যেমন F7 করে:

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

যে ওয়ার্কারকে তার থ্রেড থেকে জিজ্ঞেস করতে হয়, সেটি `navigator.lib.plugins.hooks.asker(job, origin)` ব্যবহার করে, যা job-এর মাধ্যমে প্রশ্নটি লুপে পৌঁছে দেয়। দীর্ঘ সময় চলা কপি ও মুছে ফেলার job-গুলো আরও পূর্ণ উদাহরণ: `navigator/lib/file_ops/filecopy.py` ও `fileerase.py`।

## মডেল ও ডেটাবেস

Navigator-এর টেবিলগুলো `navigator/models/`-এর অধীনে মডেল ডকুমেন্ট, প্রতিটি একটি ডিরেক্টরিতে, যেকোনো কম্পোনেন্টের মতোই তৈরি:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

এগুলো ক্লাসের মাধ্যমে ব্যবহার করুন; ডেটাবেস খোলা হয় `main()`-এ, এবং প্রতিটি টেস্ট একটি খালি `:memory:` ডেটাবেস পায়।

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

কোয়েরি দ্রুত, তবু ডিস্ক অ্যাক্সেস: একটি হ্যান্ডলার থেকে সেগুলো কম রাখুন, এবং বড় কাজ একটি থ্রেডে করুন। [ডেটাবেস](12-database.md) মডেল, কোয়েরি ও মাইগ্রেশন নিয়ে আলোচনা করে।
