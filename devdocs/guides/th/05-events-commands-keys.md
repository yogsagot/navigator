<!-- source: 720aa5a61f92 -->
# เหตุการณ์ คำสั่ง และปุ่ม

อินพุตเดินทางลงไปยังวิดเจ็ตที่มีโฟกัส ส่วนเหตุการณ์ของวิดเจ็ตเองเดินทางขึ้นจากวิดเจ็ตนั้น คำสั่งคือเหตุการณ์ที่ผู้ใช้ขอด้วยปุ่ม เมนู หรือปุ่มในกล่องโต้ตอบ ไม่ว่าแป้นพิมพ์จะอยู่ที่ใด

## เหตุการณ์และตัวจัดการ

[`Event`](../../reference/navkit/events.md#event) เป็น dataclass แบบ frozen ชื่อตัวจัดการของเหตุการณ์ได้มาจากชื่อคลาส: ตัด `Event` ออก แปลงส่วนที่เหลือเป็น snake_case แล้วเติม `on_` ข้างหน้า

| เหตุการณ์ | ตัวจัดการ |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (ของคุณเอง) | `on_click` |
| `MakeDirectory` (คำสั่ง) | `on_make_directory` |

ตัวจัดการทุกตัวเป็น `async def` และคืนค่า `True` เมื่อจัดการเหตุการณ์นั้นแล้ว

## ส่งเหตุการณ์ของคุณเอง

ประกาศเหตุการณ์ ระบุไว้ใน `emits` ของวิดเจ็ต แล้วส่งด้วย [`emit()`](../../reference/navkit/widget.md#widgetemit) เหตุการณ์จะไปถึงตัววิดเจ็ตเองก่อน จากนั้นไปยังบรรพบุรุษทีละตัว แล้วจึงไปยังแอปพลิเคชัน และหยุดที่ตัวจัดการตัวแรกที่คืนค่า `True`

```python
from dataclasses import dataclass

from navkit.events import Event


@dataclass(frozen=True, slots=True)
class PickedEvent(Event):  # handled by on_picked
    name: str
```

<!-- test -->
```python
from navkit.application import Application
from navkit.events import Event, KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class PickedEvent(Event):  # no fields, so no @dataclass needed
    pass


class Chooser(Widget):
    emits = (PickedEvent,)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True

    async def on_key(self, event):
        if event.matches("enter"):
            await self.emit(PickedEvent())
            return True
        return False


class Window(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.picked = 0
        self.chooser = self.add(Chooser())

    async def on_picked(self, event):
        self.picked += 1
        return True


window = Window()
app = Application(window, terminal=FakeTerminal())
window.chooser.focus()
run_app(app, [KeyEvent("enter")])
assert window.picked == 1
```

มาร์กอัปเชื่อมเหตุการณ์ของวิดเจ็ตลูกเข้ากับเมธอดผ่าน id ของมัน: `on_<id>_<event>` (ดู [ภาษา `.nml`](07-nml-syntax.md))

## คำสั่ง

[`Command`](../../reference/navkit/commands.md#command) คือเหตุการณ์ที่มี `title` สำหรับเมนูและแถบปุ่ม คำสั่งถูกส่งจากวิดเจ็ตที่มีโฟกัสออกไปด้านนอก ดังนั้น **วิดเจ็ตที่ใกล้ที่สุดซึ่งมีตัวจัดการจะเป็นผู้ทำงานคำสั่งนั้น** ไม่ว่าใครจะเป็นผู้ผูกปุ่มไว้

```python
from dataclasses import dataclass

from navkit.commands import Command


class MakeDirectory(Command):
    title = "Make directory"
    key_title = "MkDir"  # shorter, for the key bar


@dataclass(frozen=True, slots=True)
class GoTo(Command):  # a command with fields is a dataclass
    title = "Go to"
    line: int = 0
```

## ตารางปุ่ม

`keys` ของวิดเจ็ตจับคู่สเปกของปุ่มเข้ากับคำสั่ง เมื่อปุ่มมาถึงวิดเจ็ตที่อยู่บนเส้นทางโฟกัส ระบบจะค้นในตารางของวิดเจ็ตนั้นก่อน `on_key` ของมัน ตารางจะรวมกันลงไปตามลำดับชั้นของคลาส โดยการผูกของคลาสย่อยเป็นฝ่ายชนะ

<!-- test -->
```python
from navkit.application import Application
from navkit.commands import Command
from navkit.events import KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Save(Command):
    title = "Save"


class Editor(Widget):
    keys = {"ctrl+s": Save, "f2": Save}

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True
        self.saved = 0
        self.modified = False

    def refusal(self, command):
        if isinstance(command, Save) and not self.modified:
            return "Nothing to save"
        return ""

    async def on_save(self, command):
        self.saved += 1
        self.modified = False
        return True

    async def on_key(self, event):
        if event.is_printable:
            self.modified = True
            return True
        return False


editor = Editor()
app = Application(editor, terminal=FakeTerminal())
editor.focus()
run_app(app, [KeyEvent("f2"), KeyEvent("a", "a"), KeyEvent("s", ctrl=True)])
assert editor.saved == 1  # the first F2 found Save disabled, so the key fell through
assert not app.command_enabled(Save)
```

- **สเปกของปุ่ม** เป็นตัวพิมพ์เล็ก ตัวปรับแต่ง (modifier) เรียงตามลำดับ `ctrl+alt+shift+super` ช่องว่างเขียนว่า `space` และ `+` เขียนว่า `plus` คอร์ด (chord) คือปุ่มหลายปุ่มที่คั่นด้วยช่องว่าง: `"ctrl+k b"` สเปกที่ไม่มีทางตรงกับปุ่มใดจะถูกปฏิเสธตั้งแต่ตอนสร้างคลาส
- **คำสั่งที่ไม่มีใครจัดการจะถูกปิดใช้งาน** และปุ่มของคำสั่งที่ถูกปิดใช้งานจะผ่านเลยไปเหมือนไม่ได้ผูกไว้
- **ตัวจัดการที่ใกล้ที่สุดเป็นผู้ตัดสิน** โอเวอร์ไรด์ [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal) เพื่อบอกเหตุผลที่ทำไม่ได้ (รายการเมนูหรือรายการบนแถบปุ่มที่เป็นสีเทาจะแสดงเหตุผลนั้นเป็นคำแนะนำเครื่องมือ) ส่วน [`enables()`](../../reference/navkit/widget.md#widgetenables) คือ `not refusal(...)`
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) คืนค่า `True`/`False` สำหรับคำสั่งแบบเปิด/ปิด ซึ่งเมนูแสดงเป็นเครื่องหมายถูก และคืน `None` สำหรับคำสั่งอื่น
- ให้เมธอดเหล่านี้อ่านค่าจากสถานะแบบรีแอคทีฟ เพราะเมนูและแถบปุ่มถามค่าเหล่านี้ทุกเฟรม

ในมาร์กอัป ตารางนี้คือบล็อก `keys:` บน root

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## ตารางของแอปพลิเคชัน

`Application.keys` ถูกตรวจก่อนวิดเจ็ตใด ๆ สำหรับปุ่มที่ต้องทำงานได้ทุกที่ และ **จะหลีกทางให้ขณะที่มีกล่องโมดัล (modal) เปิดอยู่** `on_key` ของแอปพลิเคชันเองจะเห็นปุ่มหลังตารางนั้นและก่อนวิดเจ็ต

```python
from navkit.application import Application
from navkit.commands import Command


class Quit(Command):
    title = "Quit"


class MyApp(Application):
    keys = {"alt+x": Quit, "f10": OpenMenu}

    async def on_quit(self, command):
        self.exit()
        return True
```

## เรียกใช้คำสั่งจากโค้ด

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) ขอคำสั่งเหมือนกับว่าปุ่มของคำสั่งนั้นถูกกด รายการเมนูและปุ่มบนแถบปุ่มเรียกเมธอดนี้ ส่วน [`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) และ [`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) ตอบสิ่งที่เมนูต้องใช้แสดงผล

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## แถบปุ่ม

แถบปุ่มของ Navigator อ่านมาจากการผูกปุ่ม: [`app.bindings()`](../../reference/navkit/app/input.md#inputbindings) คือทุกปุ่มที่ขอคำสั่งจากตำแหน่งที่แป้นพิมพ์อยู่ในขณะนี้ เรียงจากใกล้ที่สุดก่อน [`key_label()`](../../reference/navkit/commands.md#key_label) สะกดชื่อปุ่มสำหรับแสดงผล และ [`key_for()`](../../reference/navkit/commands.md#key_for) หาปุ่มที่ใช้เรียกคำสั่งหนึ่ง

<!-- test -->
```python
from navkit.application import Application
from navkit.commands import Command, key_for, key_label
from navkit.widget import Widget


class View(Command):
    title = "View"


class Edit(Command):
    title = "Edit"


class Files(Widget):
    keys = {"f3": View, "f4": Edit}

    async def on_view(self, command):
        return True


files = Files()
app = Application(files)
files.can_focus = True
files.focus()
assert {key: type(command) for key, command in app.bindings().items()} == {"f3": View, "f4": Edit}
assert app.command_enabled(View) and not app.command_enabled(Edit)  # nobody handles Edit
assert key_label(key_for(app, View)) == "F3"
```

ดังนั้นแถบปุ่มจะแสดง *F3 ดู* เต็มที่ และ *F4 แก้ไข* เป็นสีเทา ปุ่มที่วิดเจ็ตรับไว้เองโดยไม่ผ่านตาราง (Space ของรายการ ลูกศรของโหมดหนึ่ง) ถูกเสนอให้แถบปุ่มผ่าน [`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) เป็นคู่ `(label, caption)` คำแนะนำปุ่มทุกรายการต้องอยู่บนแถบปุ่ม ไม่ใช่ในกรอบของหน้าต่าง
