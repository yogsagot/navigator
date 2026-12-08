<!-- source: c908dedc028d -->
# Navigator के भीतर

फ़ाइल प्रबंधक एक navkit ऐप्लिकेशन है जिसका रूट विजेट एक navml कंपोनेंट है। यह पृष्ठ बताता है कि चीज़ें कहाँ हैं, और सबसे अधिक किए जाने वाले बदलावों से गुज़रता है: एक कमांड, एक सेटिंग, एक फ़ाइल ऑपरेशन।

## चीज़ें कहाँ हैं

| पाथ | क्या |
|---|---|
| `navigator/__main__.py` | `main()`, कमांड लाइन, और [`Navigator`](../../reference/navigator/__main__.md#navigator), ऐप्लिकेशन |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell), रूट विजेट: कंसोल, डेस्कटॉप, मेनू पट्टी, कमांड लाइन, कुंजी पट्टी |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), दो पैनलों वाली विंडो, फ़ीचर के अनुसार मिक्सिन में बँटी हुई |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel), एक फ़ाइल सूची |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | कमांड, उन्हें हैंडल करने वाले विजेटों के साथ समूहित |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md), `navigator.ini` का हर सेक्शन |
| `navigator/lib/` | मॉडल: ड्राइव, फ़ाइल ऑपरेशन, व्यूअर, संपादक, कॉन्फ़िगरेशन |
| `navigator/models/` | डेटाबेस की टेबल, हर एक एक मॉडल दस्तावेज़ |

**`navigator.__main__` से कभी कोई विजेट इम्पोर्ट न करें।** वह मॉड्यूल पहले से `__main__` के रूप में लोड है, और उसे नाम से इम्पोर्ट करने पर हर क्लास की दूसरी प्रति बन जाती है। हर विजेट को उसके अपने मॉड्यूल से इम्पोर्ट करें:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## स्टार्टअप

`main()` डिस्क को छूने वाला सब कुछ इसी क्रम में करता है, फिर ऐप्लिकेशन बनाकर चलाता है:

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

`Navigator.__init__` डिस्क को नहीं छूता, इसीलिए टेस्ट उसे सीधे बना सकता है। यह `Shell` बनाता है, जो मेनू पट्टी, डेस्कटॉप और पहला `Manager` बनाता है। [`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start) फिर सहेजा गया डेस्कटॉप वापस लाता है, टाइमर शुरू करता है, और सबसे अंत में प्लगइन शुरू करता है, उनकी प्रतीक्षा किए बिना।

ऐप्लिकेशन से मुख्य ऑब्जेक्ट एक ऐट्रिब्यूट की दूरी पर हैं:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## पैनल

पैनल एक निर्देशिका दिखाता है। उसका स्थान [`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation) है, एक `Location`, जो किसी भी ड्राइव पर काम करता है; `Panel.path` वही है पर स्थानीय `Path` के रूप में, और किसी अन्य ड्राइव पर एक्सेप्शन उठाता है।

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

सूची एक थ्रेड पर पढ़ी जाती है। जो कोड पैनल को कहीं ले जाकर फिर `items` पढ़ता है, उसे पढ़ने की प्रतीक्षा करनी होगी (टेस्ट में [`LISTED`](16-testing.md#थ्रेड-पर-काम-की-प्रतीक्षा))।

## कमांड

कमांड एक छोटी क्लास है, `Event` की सबक्लास, जिसका नाम DN के `cm*` कमांड पर रखा जाता है जहाँ ऐसा कमांड था। इसमें कोई कोड नहीं होता; हैंडलर उसी के नाम पर snake case में एक `on_*` मेथड है, उस विजेट पर जो उसका उत्तर देता है।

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

कुंजी, मेनू आइटम, कुंजी पट्टी और कमांड पैलेट सभी फ़ोकस वाले विजेट से कमांड भेजते हैं; हैंडलर वाला निकटतम विजेट उसे चलाता है। जिस कमांड को कोई हैंडल नहीं करता, वह धूसर हो जाता है। तंत्र के लिए [इवेंट, कमांड और कुंजियाँ](05-events-commands-keys.md) देखें।

## शुरू से अंत तक एक कमांड जोड़ना

उदाहरण फ़ाइल प्रबंधक में Alt+Z पर *पैनल > चयन का आकार* जोड़ता है।

**1. कमांड**, `navigator/widgets/manager/commands.py` में (और उसके `__all__` में):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. हैंडलर।** मिक्सिन मेथड काम शुरू करता है और तुरंत लौट आता है; हैंडलर कभी संवाद बॉक्स की await नहीं करता।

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

एक-पंक्ति का काम इसके बजाय मार्कअप के `commands:` सेक्शन में जा सकता है, जैसे `manager.nml` के अधिकांश जाते हैं: `ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`।

**3. यह कब चल सकता है।** `refusal()` बताता है कि क्यों नहीं, या `""` लौटाता है; मेनू आइटम कारण को अपने टूलटिप के रूप में दिखाता है।

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. कुंजी और मेनू आइटम**, `manager.nml` में: `keys:` में एक पंक्ति और *पैनल* मेनू में एक प्रविष्टि।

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

आइटम वह कुंजी दिखाता है जो तालिका बाइंड करती है; `key='Alt-Z'` केवल उस कमांड के लिए है जिसे कोई तालिका बाइंड नहीं करती। पूरे ऐप्लिकेशन का कमांड इसके बजाय `Navigator.keys` और `main_menu.nml` में जाता है।

**5. फिर से जनरेट करें और जाँचें:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

`keybindings.ini` में कमांड की पंक्ति उसकी क्लास का नाम snake case में है, इसलिए क्लास का नाम बदलने से उपयोगकर्ता की बाइंडिंग का नाम भी बदल जाता है।

## सेटिंग्स

हर सेटिंग साझा `SETTINGS` पर एक [`Section`](../../reference/navigator/settings.md#section) का फ़ील्ड है। मान रिएक्टिव होता है: जो कोड उसे किसी इफ़ेक्ट या बाइंडिंग में पढ़ता है, वह बदलाव का अनुसरण करता है।

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

मार्कअप में उससे बाइंड करें: `visible: SETTINGS.editor.show_options`।

**नई सेटिंग जोड़ने** का अर्थ है सेक्शन पर एक [`Setting`](../../reference/navigator/settings.md#setting), उसे पढ़ने वाले कोड के साथ। डिफ़ॉल्ट का टाइप तय करता है कि फ़ाइल का पाठ कैसे पार्स हो; `doc` फ़ाइल में टिप्पणी और सेटअप पृष्ठ पर टूलटिप है।

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

फिर चेक बॉक्स को अपना नाम पृष्ठ के समूह टपल (`BEHAVIOR`, `DISPLAY`) के अंत में चाहिए, और सेटअप पृष्ठ की `.nml` में उस `CheckBoxes` के `items` के अंत में एक कैप्शन। नया सेक्शन `SECTIONS` में भी जोड़ा जाता है और `Settings` पर एनोटेट किया जाता है।

बदलना और सहेजना, जैसा सेटअप संवाद बॉक्स का OK करता है:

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

`save(section=...)` फ़ाइल को फिर से पढ़ता है और केवल वही सेक्शन बदलता है, इसलिए अन्यत्र हाथ से किए गए बदलाव बचे रहते हैं। जो विंडो अक्सर सहेजती है, वहाँ से `navigator.settings.save_or_say(section, app)` उपयोग करें, जो विफलता की सूचना एक बार देता है।

## ड्राइव और `Location`

फ़ाइलें डिस्क पर, सर्वर पर, आर्काइव में या मेमोरी में हो सकती हैं। [`Location`](../../reference/navigator/lib/drives/location.md#location) बताता है कि कहाँ; `drive_of()` उसके लिए जो [ड्राइव](../../reference/navigator/lib/drives/base.md#drive) ढूँढता है, वही वहाँ पढ़ता और लिखता है। किसी भी ड्राइव पर काम करने वाला कोड `Location` लेता है और उस पर कभी `open()` या `os.*` कॉल नहीं करता।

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

ड्राइव घोषित करती है कि वह क्या कर सकती है; कमांड देने से पहले पूछें:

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

## फ़ाइल ऑपरेशन करना

फ़ाइलें बदलने वाली हर चीज़ पर दो नियम लागू होते हैं:

- **लूप से बाहर।** काम [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress) के ज़रिए एक थ्रेड पर चलता है, जो प्रगति बॉक्स तभी दिखाता है जब काम लंबा चले। थ्रेड और लूप एक [`Job`](../../reference/navigator/lib/system/job.md#job) साझा करते हैं: सादे फ़ील्ड और एक रोकने का फ़्लैग, कभी कोई विजेट या रिएक्टिव स्थिति नहीं।
- **`file.*` हुक के ज़रिए।** `before` से पूछें (कोई प्लगइन मना कर सकता है) और `after` से बताएँ, वरना कोई सुरक्षा प्लगइन बायपास हो जाता है। हुक `navigator/lib/plugins/hooks.py` में घोषित हैं।

हैंडलर द्वारा स्पॉन किया गया एक Manager मेथड, जो चुनी गई फ़ाइलों को ट्रंकेट करता है:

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

जिस ऑपरेशन का अपना हुक है (कॉपी, मिटाना, mkdir, नाम बदलना...), वह `HOOKS.before(name, **payload)` और `HOOKS.fire(name, **payload)` सीधे उपयोग करता है, जैसे F7 करता है:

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

जिस वर्कर को अपने थ्रेड से पूछना हो, वह `navigator.lib.plugins.hooks.asker(job, origin)` उपयोग करता है, जो प्रश्न को job के ज़रिए लूप तक पहुँचाता है। लंबे चलने वाले कॉपी और मिटाने के job अधिक पूर्ण उदाहरण हैं: `navigator/lib/file_ops/filecopy.py` और `fileerase.py`।

## मॉडल और डेटाबेस

Navigator की टेबल `navigator/models/` के अंतर्गत मॉडल दस्तावेज़ हैं, हर एक अपनी निर्देशिका में, किसी भी कंपोनेंट की तरह बनाए गए:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

उन्हें क्लास के ज़रिए उपयोग करें; डेटाबेस `main()` में खोला जाता है, और हर टेस्ट को एक खाली `:memory:` डेटाबेस मिलता है।

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

क्वेरी तेज़ हैं पर फिर भी डिस्क अभिगम हैं: हैंडलर से उन्हें कम रखें, और भारी काम थ्रेड पर करें। [डेटाबेस](12-database.md) मॉडल, क्वेरी और माइग्रेशन को कवर करता है।
