<!-- source: c908dedc028d -->
# Navigator შიგნიდან

ფაილ-მენეჯერი არის navkit-ის აპლიკაცია, რომლის ძირეული ვიჯეტი navml-ის კომპონენტია. ეს გვერდი აჩვენებს, სად რა მდებარეობს, და განიხილავს ყველაზე ხშირად შეტანილ ცვლილებებს: ბრძანებას, პარამეტრს, ფაილურ ოპერაციას.

## სად რა მდებარეობს

| ბილიკი | რა |
|---|---|
| `navigator/__main__.py` | `main()`, ბრძანების ხაზი და [`Navigator`](../../reference/navigator/__main__.md#navigator), აპლიკაცია |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell), ძირეული ვიჯეტი: კონსოლი, სამუშაო მაგიდა, მენიუს ზოლი, ბრძანების ხაზი, ღილაკების ზოლი |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), ორპანელიანი ფანჯარა, ფუნქციების მიხედვით მიქსინებად (mixin) დაყოფილი |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel), ფაილების ერთი სია |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | ბრძანებები, დაჯგუფებული იმ ვიჯეტებთან ერთად, რომლებიც მათ ამუშავებს |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md), `navigator.ini`-ის ყველა სექცია |
| `navigator/lib/` | მოდელები: დისკები, ფაილური ოპერაციები, მნახველი, რედაქტორი, კონფიგურაცია |
| `navigator/models/` | მონაცემთა ბაზის ცხრილები, თითოეული — ერთი მოდელის დოკუმენტი |

**არასოდეს მოახდინოთ ვიჯეტის იმპორტი `navigator.__main__`-დან.** ეს მოდული უკვე ჩატვირთულია როგორც `__main__`, და მისი სახელით იმპორტი ყველა კლასის მეორე ასლს ქმნის. თითოეული ვიჯეტის იმპორტი მოახდინეთ მისივე მოდულიდან:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## გაშვება

`main()` ასრულებს ყველაფერს, რაც დისკს ეხება, ამ თანმიმდევრობით, შემდეგ კი აწყობს აპლიკაციას და უშვებს მას:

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

`Navigator.__init__` დისკს არ ეხება, ამიტომაც შეუძლია ტესტს ის პირდაპირ შექმნას. ის ქმნის `Shell`-ს, რომელიც ქმნის მენიუს ზოლს, სამუშაო მაგიდას და პირველ `Manager`-ს. შემდეგ [`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start) აღადგენს შენახულ სამუშაო მაგიდას, უშვებს ტაიმერებს და ბოლოს — დანამატებს, მათ მოლოდინის გარეშე.

აპლიკაციიდან მთავარი ობიექტები ერთი ატრიბუტით არის დაშორებული:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## პანელები

პანელი ერთ საქაღალდეს აჩვენებს. მისი ადგილია [`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation), ობიექტი `Location`, რომელიც ნებისმიერ დისკზე მუშაობს; `Panel.path` იგივეა ლოკალური `Path`-ის სახით და ნებისმიერ სხვა დისკზე გამონაკლისს აგდებს.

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

სია ნაკადში იკითხება. კოდმა, რომელიც პანელს გადაადგილებს და შემდეგ `items`-ს კითხულობს, წაკითხვას უნდა დაელოდოს (ტესტებში — [`LISTED`](16-testing.md#ნაკადში-მიმდინარე-სამუშაოს-მოლოდინი)).

## ბრძანებები

ბრძანება პატარა კლასია, `Event`-ის ქვეკლასი, რომელსაც DN-ის `cm*` ბრძანების სახელი ჰქვია, სადაც ასეთი არსებობდა. ის კოდს არ შეიცავს; დამმუშავებელი არის `on_*` მეთოდი, მისი სახელით snake case-ში დასახელებული, იმ ვიჯეტზე, რომელიც მას პასუხობს.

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

ღილაკი, მენიუს პუნქტი, ღილაკების ზოლი და ბრძანებების პალიტრა ბრძანებას ფოკუსში მყოფი ვიჯეტიდან აგზავნის; მას უახლოესი ვიჯეტი ასრულებს, რომელსაც დამმუშავებელი აქვს. ბრძანება, რომელსაც არავინ ამუშავებს, ნაცრისფრად ჩანს. მექანიზმი აღწერილია გვერდზე [მოვლენები, ბრძანებები და ღილაკები](05-events-commands-keys.md).

## ბრძანების დამატება თავიდან ბოლომდე

მაგალითი ფაილ-მენეჯერს ამატებს პუნქტს *პანელი > მონიშნულის ზომა* ღილაკზე Alt+Z.

**1. ბრძანება**, ფაილში `navigator/widgets/manager/commands.py` (და მის `__all__`-ში):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. დამმუშავებელი.** მიქსინის მეთოდი სამუშაოს იწყებს და მაშინვე ბრუნდება; დამმუშავებელი დიალოგს არასოდეს ელოდება.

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

ერთსტრიქონიანი კოდი შეიძლება ამის ნაცვლად მარკირების სექციაში `commands:` ჩაიწეროს, როგორც `manager.nml`-ის უმეტესი ბრძანებაა: `ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. როდის შეიძლება მისი შესრულება.** `refusal()` აბრუნებს მიზეზს, რატომ არა, ან `""`-ს; მენიუს პუნქტი ამ მიზეზს მინიშნებად აჩვენებს.

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. ღილაკი და მენიუს პუნქტი**, ფაილში `manager.nml`: სტრიქონი სექციაში `keys:` და პუნქტი მენიუში *პანელი*.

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

პუნქტი აჩვენებს ღილაკს, რომელსაც ცხრილი ანიჭებს; `key='Alt-Z'` მხოლოდ იმ ბრძანებისთვისაა, რომელსაც არცერთი ცხრილი არ ანიჭებს ღილაკს. მთელი აპლიკაციის ბრძანება ამის ნაცვლად `Navigator.keys`-სა და `main_menu.nml`-ში იწერება.

**5. ხელახლა გენერირება და შემოწმება:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

ბრძანების სტრიქონი `keybindings.ini`-ში მისი კლასის სახელია snake case-ში, ამიტომ კლასის სახელის გადარქმევა მომხმარებლის მინიჭებასაც გადაარქმევს სახელს.

## პარამეტრები

ყოველი პარამეტრი საერთო `SETTINGS`-ზე არსებული [`Section`](../../reference/navigator/settings.md#section)-ის ველია. მნიშვნელობა რეაქტიულია: კოდი, რომელიც მას ეფექტში ან მიბმაში კითხულობს, ცვლილებას მიჰყვება.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

მარკირებაში მიაბით მას: `visible: SETTINGS.editor.show_options`.

**ახლის დამატება** ნიშნავს სექციაზე [`Setting`](../../reference/navigator/settings.md#setting)-ის დამატებას, იმ კოდთან ერთად, რომელიც მას კითხულობს. ნაგულისხმევი მნიშვნელობის ტიპი განსაზღვრავს, როგორ გაანალიზდება ფაილის ტექსტი; `doc` არის კომენტარი ფაილში და მინიშნება პარამეტრების გვერდზე.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

ალამს შემდეგ სჭირდება მისი სახელი გვერდის ჯგუფის კორტეჟის ბოლოს (`BEHAVIOR`, `DISPLAY`) და წარწერა იმ `CheckBoxes`-ის `items`-ის ბოლოს, პარამეტრების გვერდის `.nml`-ში. ახალი სექცია ასევე ემატება `SECTIONS`-ს და ანოტირდება `Settings`-ზე.

შეცვლა და შენახვა, როგორც ამას პარამეტრების დიალოგის OK აკეთებს:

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

`save(section=...)` ფაილს ხელახლა კითხულობს და მხოლოდ ამ სექციას ცვლის, ამიტომ ხელით შეტანილი ცვლილებები სხვაგან შენარჩუნდება. ფანჯრიდან, რომელიც ხშირად ინახავს, გამოიყენეთ `navigator.settings.save_or_say(section, app)`, რომელიც შეცდომას ერთხელ აცნობებს.

## დისკები და `Location`

ფაილები შეიძლება იყოს დისკზე, სერვერზე, არქივში ან მეხსიერებაში. [`Location`](../../reference/navigator/lib/drives/location.md#location) ამბობს, სად; [დისკი](../../reference/navigator/lib/drives/base.md#drive), რომელსაც მისთვის `drive_of()` პოულობს, იქ კითხულობს და წერს. კოდი, რომელიც ნებისმიერ დისკზე უნდა მუშაობდეს, `Location`-ს იღებს და მასზე არასოდეს იძახებს `open()`-ს ან `os.*`-ს.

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

დისკი აცხადებს, რისი გაკეთება შეუძლია; იკითხეთ, სანამ ბრძანებას შესთავაზებთ:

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

## ფაილური ოპერაციის შესრულება

ყველაფერზე, რაც ფაილებს ცვლის, ორი წესი მოქმედებს:

- **ციკლის გარეთ.** სამუშაო ნაკადში სრულდება [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress)-ის მეშვეობით, რომელიც პროგრესის ფანჯარას მხოლოდ მაშინ აჩვენებს, თუ ის დიდხანს გრძელდება. ნაკადი და ციკლი იზიარებენ [`Job`](../../reference/navigator/lib/system/job.md#job)-ს: ჩვეულებრივ ველებს და გაჩერების ალამს, არასოდეს ვიჯეტს ან რეაქტიულ მდგომარეობას.
- **`file.*` ჰუკების გავლით.** ჰკითხეთ `before` (დანამატს შეუძლია უარი თქვას) და აცნობეთ `after`, თორემ დამცავი დანამატი გვერდს აუვლის. ჰუკები გამოცხადებულია ფაილში `navigator/lib/plugins/hooks.py`.

Manager-ის მეთოდი, რომელსაც დამმუშავებელი უშვებს და რომელიც მონიშნულ ფაილებს ნულ ზომამდე კვეცს:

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

ოპერაცია, რომელსაც საკუთარი ჰუკი აქვს (კოპირება, წაშლა, mkdir, სახელის გადარქმევა...), პირდაპირ იყენებს `HOOKS.before(name, **payload)`-სა და `HOOKS.fire(name, **payload)`-ს, როგორც ამას F7 აკეთებს:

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

შემსრულებელს (worker), რომელსაც თავისი ნაკადიდან კითხვის დასმა სჭირდება, `navigator.lib.plugins.hooks.asker(job, origin)` ეხმარება, რომელიც შეკითხვას ციკლს Job-ის გავლით გადასცემს. უფრო სრული მაგალითებია ხანგრძლივი კოპირებისა და წაშლის ამოცანები: `navigator/lib/file_ops/filecopy.py` და `fileerase.py`.

## მოდელები და მონაცემთა ბაზა

Navigator-ის ცხრილები მოდელის დოკუმენტებია `navigator/models/`-ში, თითოეული ცალკე საქაღალდეში, და ნებისმიერი კომპონენტის მსგავსად აიგება:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

გამოიყენეთ ისინი კლასის გავლით; მონაცემთა ბაზა იხსნება `main()`-ში, ყოველი ტესტი კი ცარიელ `:memory:` ბაზას იღებს.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

მოთხოვნები სწრაფია, მაგრამ მაინც დისკზე წვდომაა: დამმუშავებლიდან ცოტა გააკეთეთ, მასობრივი სამუშაო კი ნაკადში შეასრულეთ. გვერდი [მონაცემთა ბაზა](12-database.md) აღწერს მოდელებს, მოთხოვნებს და მიგრაციას.
