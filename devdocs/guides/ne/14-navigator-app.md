<!-- source: c908dedc028d -->
# Navigator भित्र

फाइल प्रबन्धक एउटा navkit एप्लिकेसन हो जसको मूल विजेट navml कम्पोनेन्ट हो। यो पृष्ठले कुन कुरा कहाँ छ भनेर देखाउँछ र प्रायः गरिने परिवर्तनहरू क्रमैसँग गरेर देखाउँछ: आदेश, सेटिङ, फाइल कार्य।

## कुन कुरा कहाँ छ

| पाथ | के |
|---|---|
| `navigator/__main__.py` | `main()`, आदेश लाइन, र [`Navigator`](../../reference/navigator/__main__.md#navigator), एप्लिकेसन |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell), मूल विजेट: कन्सोल, डेस्कटप, मेनु पट्टी, आदेश लाइन, कुञ्जी पट्टी |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), दुई-प्यानल विन्डो, सुविधाअनुसार मिक्सिनहरूमा बाँडिएको |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel), एउटा फाइल सूची |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | आदेशहरू, तिनलाई ह्यान्डल गर्ने विजेटहरूसँगै समूहबद्ध |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md), `navigator.ini` का सबै खण्ड |
| `navigator/lib/` | मोडेलहरू: ड्राइभ, फाइल कार्य, दर्शक, सम्पादक, कन्फिगरेसन |
| `navigator/models/` | डाटाबेसका तालिकाहरू, हरेकको एउटा मोडेल डकुमेन्ट |

**`navigator.__main__` बाट कहिल्यै विजेट इम्पोर्ट नगर्नुहोस्।** त्यो मोड्युल `__main__` का रूपमा पहिल्यै लोड भइसकेको हुन्छ, र यसलाई नामले इम्पोर्ट गर्दा हरेक क्लासको दोस्रो प्रति बन्छ। हरेक विजेटलाई यसको आफ्नै मोड्युलबाट इम्पोर्ट गर्नुहोस्:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## सुरुवात

`main()` ले डिस्क छुने सबै काम यही क्रममा गर्छ, अनि एप्लिकेसन बनाएर चलाउँछ:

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

`Navigator.__init__` ले कुनै डिस्क छुँदैन, त्यसैले टेस्टले यसलाई सिधै बनाउन सक्छ। यसले `Shell` बनाउँछ, जसले मेनु पट्टी, डेस्कटप र पहिलो `Manager` बनाउँछ। त्यसपछि [`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start) ले बचत गरिएको डेस्कटप फर्काउँछ, टाइमरहरू सुरु गर्छ, र अन्तिममा प्लगइनहरू सुरु गर्छ, तिनलाई पर्खँदैन।

एप्लिकेसनबाट मुख्य वस्तुहरू एउटै एट्रिब्युट टाढा छन्:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## प्यानलहरू

प्यानलले एउटा फोल्डर देखाउँछ। यसको स्थान [`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation) हो, एउटा `Location`, जसले जुनसुकै ड्राइभमा काम गर्छ; `Panel.path` त्यही कुरा स्थानीय `Path` का रूपमा हो र अरू कुनै ड्राइभमा एक्सेप्सन उठाउँछ।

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

सूची थ्रेडमा पढिन्छ। प्यानल सारेर `items` पढ्ने कोडले पढाइ पर्खनुपर्छ (टेस्टमा, [`LISTED`](16-testing.md#थ्रेडमा-भइरहेको-कामको-पर्खाइ))।

## आदेशहरू

आदेश एउटा सानो क्लास हो, `Event` को सबक्लास, जुन DN मा `cm*` आदेश थियो भने त्यसकै नाममा राखिन्छ। यसमा कुनै कोड हुँदैन; ह्यान्डलर यसलाई जवाफ दिने विजेटमा snake case मा यसकै नाम भएको `on_*` मेथड हो।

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

कुञ्जी, मेनु प्रविष्टि, कुञ्जी पट्टी र आदेश प्यालेट सबैले फोकस भएको विजेटबाट आदेश पठाउँछन्; ह्यान्डलर भएको सबैभन्दा नजिकको विजेटले यसलाई चलाउँछ। कसैले ह्यान्डल नगर्ने आदेश धमिलो देखिन्छ। संयन्त्रका लागि [इभेन्ट, आदेश र कुञ्जीहरू](05-events-commands-keys.md) हेर्नुहोस्।

## आदेश थप्ने, सुरुदेखि अन्त्यसम्म

यो उदाहरणले फाइल प्रबन्धकमा Alt+Z मा *प्यानल > Selection size* थप्छ।

**1. आदेश**, `navigator/widgets/manager/commands.py` मा (र यसको `__all__` मा):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. ह्यान्डलर।** मिक्सिन मेथडले काम सुरु गर्छ र तुरुन्तै फर्किन्छ; ह्यान्डलरले कहिल्यै संवाद बाकस पर्खँदैन।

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

एक लाइनको आदेश मार्कअपको `commands:` खण्डमा पनि राख्न सकिन्छ, जस्तो `manager.nml` का धेरैजसो छन्: `ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`।

**3. कहिले चल्न सक्छ।** `refusal()` ले किन चल्न सक्दैन भन्ने फर्काउँछ, वा `""`; मेनु प्रविष्टिले कारणलाई टुलटिपका रूपमा देखाउँछ।

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. कुञ्जी र मेनु प्रविष्टि**, `manager.nml` मा: `keys:` मा एउटा लाइन र *प्यानल* मेनुमा एउटा प्रविष्टि।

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

प्रविष्टिले तालिकाले बाइन्ड गरेको कुञ्जी देखाउँछ; `key='Alt-Z'` कुनै तालिकाले बाइन्ड नगरेको आदेशका लागि मात्र हो। पूरै एप्लिकेसनको आदेश त्यसको सट्टा `Navigator.keys` र `main_menu.nml` मा जान्छ।

**5. फेरि जेनेरेट गर्नुहोस् र जाँच्नुहोस्:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

`keybindings.ini` मा आदेशको लाइन snake case मा यसको क्लासको नाम हो, त्यसैले क्लासको नाम बदल्दा प्रयोगकर्ताको बाइन्डिङको नाम पनि बदलिन्छ।

## सेटिङहरू

हरेक सेटिङ साझा `SETTINGS` मा रहेको [`Section`](../../reference/navigator/settings.md#section) को फिल्ड हो। मान रियाक्टिभ हुन्छ: इफेक्ट वा बाइन्डिङमा यसलाई पढ्ने कोडले परिवर्तनलाई पछ्याउँछ।

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

मार्कअपमा, यसमा बाइन्ड गर्नुहोस्: `visible: SETTINGS.editor.show_options`।

**नयाँ थप्नु** भनेको खण्डमा एउटा [`Setting`](../../reference/navigator/settings.md#setting), र त्यसलाई पढ्ने कोड हो। पूर्वनिर्धारित मानको प्रकारले फाइलको पाठ कसरी पार्स हुन्छ भन्ने निर्धारण गर्छ; `doc` फाइलमा टिप्पणी र सेटअप पृष्ठमा टुलटिप हो।

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

त्यसपछि चेक बाकसका लागि पृष्ठको समूह टपल (`BEHAVIOR`, `DISPLAY`) को अन्त्यमा यसको नाम र सेटअप पृष्ठको `.nml` मा त्यो `CheckBoxes` को `items` को अन्त्यमा क्याप्सन चाहिन्छ। नयाँ खण्ड `SECTIONS` मा पनि थपिन्छ र `Settings` मा एनोटेट गरिन्छ।

सेटअप संवाद बाकसको OK ले जस्तै, बदल्ने र बचत गर्ने:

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

`save(section=...)` ले फाइल फेरि पढ्छ र त्यो खण्ड मात्र बदल्छ, त्यसैले अन्यत्र हातले गरिएका सम्पादनहरू बाँकी रहन्छन्। बारम्बार बचत गर्ने विन्डोबाट `navigator.settings.save_or_say(section, app)` प्रयोग गर्नुहोस्, जसले असफलता एक पटक मात्र जनाउँछ।

## ड्राइभहरू र `Location`

फाइलहरू डिस्कमा, सर्भरमा, संग्रहभित्र वा मेमोरीमा हुन सक्छन्। [`Location`](../../reference/navigator/lib/drives/location.md#location) ले कहाँ भन्ने बताउँछ; `drive_of()` ले यसका लागि भेट्टाउने [ड्राइभ](../../reference/navigator/lib/drives/base.md#drive) ले त्यहाँ पढ्छ र लेख्छ। जुनसुकै ड्राइभमा काम गर्ने कोडले `Location` लिन्छ र यसमा कहिल्यै `open()` वा `os.*` कल गर्दैन।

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

ड्राइभले आफूले के गर्न सक्छ भन्ने घोषणा गर्छ; आदेश प्रस्ताव गर्नुअघि सोध्नुहोस्:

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

## फाइल कार्य गर्ने

फाइलहरू बदल्ने जुनसुकै कामका लागि दुई नियम लागू हुन्छन्:

- **लुपबाहिर।** काम [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress) मार्फत थ्रेडमा चल्छ, जसले लामो समय लागेमा मात्र प्रगति बाकस देखाउँछ। थ्रेड र लुपले एउटा [`Job`](../../reference/navigator/lib/system/job.md#job) साझा गर्छन्: साधारण फिल्डहरू र रोक्ने फ्ल्याग, कहिल्यै विजेट वा रियाक्टिभ अवस्था होइन।
- **`file.*` हुकहरू मार्फत।** `before` सोध्नुहोस् (प्लगइनले अस्वीकार गर्न सक्छ) र `after` भन्नुहोस्, नत्र सुरक्षा गर्ने प्लगइन छलिन्छ। हुकहरू `navigator/lib/plugins/hooks.py` मा घोषणा गरिएका छन्।

ह्यान्डलरले सुरु गरेको Manager मेथड, जसले छानिएका फाइलहरूलाई शून्य लम्बाइमा काट्छ:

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

आफ्नै हुक भएको कार्य (प्रतिलिपि, मेटाउने, mkdir, नाम बदल्ने...) ले F7 ले जस्तै `HOOKS.before(name, **payload)` र `HOOKS.fire(name, **payload)` सिधै प्रयोग गर्छ:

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

आफ्नो थ्रेडबाट सोध्नुपर्ने वर्करले `navigator.lib.plugins.hooks.asker(job, origin)` प्रयोग गर्छ, जसले प्रश्न जबमार्फत लुपमा पुर्‍याउँछ। लामो समय चल्ने प्रतिलिपि र मेटाउने जबहरू पूर्ण उदाहरण हुन्: `navigator/lib/file_ops/filecopy.py` र `fileerase.py`।

## मोडेलहरू र डाटाबेस

Navigator का तालिकाहरू `navigator/models/` अन्तर्गत मोडेल डकुमेन्टहरू हुन्, हरेकको एउटा फोल्डर, जुनसुकै कम्पोनेन्टजस्तै बनाइन्छ:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

तिनलाई क्लास मार्फत प्रयोग गर्नुहोस्; डाटाबेस `main()` मा खोलिन्छ, र हरेक टेस्टले खाली `:memory:` डाटाबेस पाउँछ।

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

क्वेरीहरू छिटो हुन्छन् तर तैपनि डिस्क पहुँच हुन्: ह्यान्डलरबाट तिनलाई थोरै राख्नुहोस्, र ठूलो काम थ्रेडमा गर्नुहोस्। [डाटाबेस](12-database.md) ले मोडेल, क्वेरी र माइग्रेसन समेट्छ।
