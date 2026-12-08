<!-- source: c908dedc028d -->
# ภายใน Navigator

ตัวจัดการไฟล์คือแอปพลิเคชัน navkit ที่มีวิดเจ็ตรากเป็นคอมโพเนนต์ navml หน้านี้บอกว่าสิ่งต่าง ๆ อยู่ที่ไหน และพาไล่ดูการเปลี่ยนแปลงที่ทำบ่อยที่สุด ได้แก่ คำสั่ง การตั้งค่า และการดำเนินการกับไฟล์

## สิ่งต่าง ๆ อยู่ที่ไหน

| พาธ | สิ่งที่อยู่ |
|---|---|
| `navigator/__main__.py` | `main()` บรรทัดคำสั่ง และ [`Navigator`](../../reference/navigator/__main__.md#navigator) ซึ่งคือแอปพลิเคชัน |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell) วิดเจ็ตราก: คอนโซล เดสก์ท็อป แถบเมนู บรรทัดคำสั่ง แถบปุ่ม |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager) หน้าต่างสองพาเนล แบ่งเป็น mixin ตามฟีเจอร์ |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel) รายการไฟล์หนึ่งรายการ |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | คำสั่งต่าง ๆ จัดกลุ่มไว้กับวิดเจ็ตที่จัดการคำสั่งนั้น |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md) ทุกส่วน (section) ของ `navigator.ini` |
| `navigator/lib/` | โมเดล: ไดรฟ์ การดำเนินการกับไฟล์ ตัวดู ตัวแก้ไข การกำหนดค่า |
| `navigator/models/` | ตารางฐานข้อมูล ตารางละหนึ่งเอกสารโมเดล |

**อย่าอิมพอร์ตวิดเจ็ตจาก `navigator.__main__`** โมดูลนั้นถูกโหลดไว้แล้วในชื่อ `__main__` การอิมพอร์ตด้วยชื่อจะสร้างสำเนาที่สองของทุกคลาส ให้อิมพอร์ตแต่ละวิดเจ็ตจากโมดูลของมันเอง:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## การเริ่มต้นทำงาน

`main()` ทำทุกอย่างที่แตะดิสก์ตามลำดับนี้ แล้วจึงสร้างแอปพลิเคชันและรัน:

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

`Navigator.__init__` ไม่แตะดิสก์เลย การทดสอบจึงสร้างมันได้โดยตรง มันสร้าง `Shell` ซึ่งสร้างแถบเมนู เดสก์ท็อป และ `Manager` ตัวแรก จากนั้น [`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start) จะคืนค่าเดสก์ท็อปที่บันทึกไว้ เริ่มตัวจับเวลา และเริ่มปลั๊กอินเป็นลำดับสุดท้ายโดยไม่รอปลั๊กอิน

จากแอปพลิเคชัน ออบเจกต์หลักอยู่ห่างไปเพียงแอตทริบิวต์เดียว:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## พาเนล

พาเนลแสดงไดเรกทอรีหนึ่งไดเรกทอรี ตำแหน่งของมันคือ [`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation) ซึ่งเป็น `Location` ที่ใช้ได้กับทุกไดรฟ์ `Panel.path` คือตำแหน่งเดียวกันในรูป `Path` บนเครื่อง และยกข้อยกเว้นบนไดรฟ์อื่น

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

รายการไฟล์ถูกอ่านบนเธรด โค้ดที่ย้ายพาเนลแล้วอ่าน `items` ต้องรอให้การอ่านเสร็จ (ในการทดสอบใช้ [`LISTED`](16-testing.md#การรองานบนเธรด))

## คำสั่ง

คำสั่งคือคลาสเล็ก ๆ เป็นคลาสย่อยของ `Event` ตั้งชื่อตามคำสั่ง `cm*` ของ DN หากมี คำสั่งไม่มีโค้ดในตัว ตัวจัดการคือเมธอด `on_*` ที่ตั้งชื่อตามคำสั่งแบบ snake case บนวิดเจ็ตที่ตอบคำสั่งนั้น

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

ปุ่ม รายการเมนู แถบปุ่ม และชุดคำสั่ง (command palette) ล้วนส่งคำสั่งออกจากวิดเจ็ตที่มีโฟกัส วิดเจ็ตที่ใกล้ที่สุดซึ่งมีตัวจัดการจะรันคำสั่งนั้น คำสั่งที่ไม่มีใครจัดการจะเป็นสีเทา ดูกลไกได้ที่ [เหตุการณ์ คำสั่ง และปุ่ม](05-events-commands-keys.md)

## การเพิ่มคำสั่งตั้งแต่ต้นจนจบ

ตัวอย่างนี้เพิ่ม *พาเนล > ขนาดส่วนที่เลือก* บน Alt+Z ให้ตัวจัดการไฟล์

**1. คำสั่ง** ใน `navigator/widgets/manager/commands.py` (และใน `__all__` ของมัน):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. ตัวจัดการ** เมธอดของ mixin เริ่มงานแล้วคืนค่าทันที ตัวจัดการไม่รอ (await) กล่องโต้ตอบเลย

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

คำสั่งบรรทัดเดียวใส่ในส่วน `commands:` ของมาร์กอัปแทนได้ เหมือนที่คำสั่งส่วนใหญ่ใน `manager.nml` ทำ: `ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`

**3. เมื่อใดที่รันได้** `refusal()` คืนเหตุผลที่รันไม่ได้ หรือ `""` รายการเมนูแสดงเหตุผลนั้นเป็นคำแนะนำ (tooltip)

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. ปุ่มและรายการเมนู** ใน `manager.nml`: บรรทัดหนึ่งใน `keys:` และรายการหนึ่งในเมนูพาเนล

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

รายการเมนูแสดงปุ่มที่ตารางปุ่มผูกไว้ `key='Alt-Z'` ใช้เฉพาะกับคำสั่งที่ไม่มีตารางใดผูก คำสั่งสำหรับทั้งแอปพลิเคชันใส่ใน `Navigator.keys` และ `main_menu.nml` แทน

**5. สร้างใหม่และตรวจสอบ:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

บรรทัดของคำสั่งใน `keybindings.ini` คือชื่อคลาสของมันแบบ snake case ดังนั้นการเปลี่ยนชื่อคลาสจะเปลี่ยนชื่อปุ่มลัดของผู้ใช้ไปด้วย

## การตั้งค่า

การตั้งค่าทุกตัวคือฟิลด์ของ [`Section`](../../reference/navigator/settings.md#section) บน `SETTINGS` ที่ใช้ร่วมกัน ค่าเป็นค่ารีแอคทีฟ (reactive): โค้ดที่อ่านค่าในเอฟเฟกต์หรือการผูกจะเปลี่ยนตามเมื่อค่าเปลี่ยน

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

ในมาร์กอัป ให้ผูกกับค่านั้น: `visible: SETTINGS.editor.show_options`

**การเพิ่มการตั้งค่าใหม่** คือการเพิ่ม [`Setting`](../../reference/navigator/settings.md#setting) ลงในส่วนนั้น พร้อมโค้ดที่อ่านมัน ชนิดของค่าเริ่มต้นกำหนดว่าข้อความในไฟล์ถูกแปลงอย่างไร `doc` คือความเห็นในไฟล์และคำแนะนำบนหน้าตั้งค่า

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

จากนั้นกล่องกาเครื่องหมายต้องมีชื่อของมันต่อท้ายทูเพิลกลุ่มของหน้านั้น (`BEHAVIOR`, `DISPLAY`) และมีคำบรรยายต่อท้าย `items` ของ `CheckBoxes` นั้นใน `.nml` ของหน้าตั้งค่า ส่วนใหม่ต้องเพิ่มลงใน `SECTIONS` และประกาศชนิด (annotate) บน `Settings` ด้วย

การเปลี่ยนค่าและบันทึก แบบที่ปุ่มตกลงของกล่องโต้ตอบตั้งค่าทำ:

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

`save(section=...)` อ่านไฟล์ใหม่และแทนที่เฉพาะส่วนนั้น การแก้ไขด้วยมือในส่วนอื่นจึงยังอยู่ จากหน้าต่างที่บันทึกบ่อย ให้ใช้ `navigator.settings.save_or_say(section, app)` ซึ่งรายงานความล้มเหลวเพียงครั้งเดียว

## ไดรฟ์และ `Location`

ไฟล์อาจอยู่บนดิสก์ บนเซิร์ฟเวอร์ ในไฟล์บีบอัด หรือในหน่วยความจำ [`Location`](../../reference/navigator/lib/drives/location.md#location) บอกว่าอยู่ที่ไหน และ[ไดรฟ์](../../reference/navigator/lib/drives/base.md#drive)ที่ `drive_of()` หาได้สำหรับตำแหน่งนั้นจะอ่านและเขียนที่นั่น โค้ดที่ตั้งใจให้ทำงานได้บนทุกไดรฟ์จะรับ `Location` และไม่เรียก `open()` หรือ `os.*` กับมันเลย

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

ไดรฟ์ประกาศว่าทำอะไรได้บ้าง ให้ถามก่อนเสนอคำสั่ง:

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

## การดำเนินการกับไฟล์

กฎสองข้อใช้กับทุกสิ่งที่เปลี่ยนแปลงไฟล์:

- **นอกลูป** งานรันบนเธรดผ่าน [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress) ซึ่งแสดงกล่องความคืบหน้าเฉพาะเมื่อใช้เวลานาน เธรดกับลูปใช้ [`Job`](../../reference/navigator/lib/system/job.md#job) ร่วมกัน: ฟิลด์ธรรมดาและแฟล็กหยุด ไม่ใช่วิดเจ็ตหรือสถานะรีแอคทีฟ
- **ผ่านฮุก `file.*`** ถาม `before` (ปลั๊กอินอาจปฏิเสธ) และแจ้ง `after` ไม่เช่นนั้นปลั๊กอินที่คอยเฝ้าจะถูกข้ามไป ฮุกประกาศไว้ใน `navigator/lib/plugins/hooks.py`

เมธอดของ Manager ที่ตัวจัดการ spawn ขึ้นมา เพื่อตัดไฟล์ที่เลือกให้ว่าง (truncate):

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

การดำเนินการที่มีฮุกของตัวเอง (คัดลอก ลบ mkdir เปลี่ยนชื่อ...) ใช้ `HOOKS.before(name, **payload)` และ `HOOKS.fire(name, **payload)` โดยตรง เหมือนที่ F7 ทำ:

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

เวิร์กเกอร์ที่ต้องถามจากเธรดของตัวเองใช้ `navigator.lib.plugins.hooks.asker(job, origin)` ซึ่งส่งคำถามไปยังลูปผ่าน job งานคัดลอกและลบที่ใช้เวลานานคือตัวอย่างที่ครบกว่า: `navigator/lib/file_ops/filecopy.py` และ `fileerase.py`

## โมเดลและฐานข้อมูล

ตารางของ Navigator คือเอกสารโมเดลใต้ `navigator/models/` ไดเรกทอรีละหนึ่งตาราง สร้างเหมือนคอมโพเนนต์ทั่วไป:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

ใช้มันผ่านคลาส ฐานข้อมูลถูกเปิดใน `main()` และแต่ละการทดสอบได้ฐานข้อมูล `:memory:` ว่าง ๆ ของตัวเอง

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

คิวรีเร็วแต่ก็ยังเป็นการเข้าถึงดิสก์ ในตัวจัดการให้ใช้แต่น้อย และทำงานจำนวนมากบนเธรด [ฐานข้อมูล](12-database.md) อธิบายโมเดล คิวรี และการย้ายสคีมา
