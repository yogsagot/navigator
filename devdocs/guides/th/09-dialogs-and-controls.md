<!-- source: 6b5688c2e2ed -->
# กล่องโต้ตอบและตัวควบคุม

กล่องโต้ตอบคือ [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog): กล่องแบบโมดัลที่มีกรอบ อยู่กลางหน้าจอ มีแถวปุ่มและคำตอบ หน้านี้สร้างกล่องโต้ตอบหนึ่งกล่อง เรียกใช้ และอ่านคำตอบของมัน

## กล่องโต้ตอบในมาร์กอัป

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

#: Find files by name.
FindDialog(Dialog):
    modal_width: 50
    modal_height: 13
    title: "Find files"
    help_topic: "find.md"

    Field:
        id: mask
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~M~ask"
        label_width: 8
        history_id: "find_mask"

    CheckBoxes:
        id: options
        y: 4
        height: 2
        anchors:
            left: 2
            right: 2
        items: ["~C~ase sensitive", "~H~idden files"]

    Label:
        x: 2
        y: 7
        width: 12
        text: "~W~here"
        link: where

    RadioButtons:
        id: where
        x: 14
        y: 7
        height: 1
        anchors:
            right: 2
        items: ["~H~ere", "~E~verywhere"]
```

```python
# find_dialog.py
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class FindDialog(Dialog):
    def accept(self) -> Any:
        """What OK answers: the mask, the two options and where to look."""
        return (
            self.mask.value,
            bool(self.options.value & 1),
            bool(self.options.value & 2),
            ("here", "everywhere")[self.where.value],
        )
```

- `modal_width`/`modal_height` กำหนดขนาดของกล่อง ส่วนคลาสฐานจัดให้อยู่กลางหน้าจอ
- ถ้าไม่มีบรรทัด `buttons:` กล่องโต้ตอบจะแสดงปุ่ม OK และ ยกเลิก ที่ด้านล่าง
- Tab เลื่อนผ่านตัวควบคุมตามลำดับในต้นไม้ โดยปุ่มของกล่องโต้ตอบเองมาเป็นลำดับสุดท้าย Alt+ตัวอักษร ไปยังตัวควบคุมที่คำบรรยายของมันทำเครื่องหมายตัวอักษรนั้นด้วย `~`

## ตัวควบคุม

| ตัวควบคุม | สิ่งที่เก็บ |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text` ตัดบรรทัดด้วย `wrap: True` ไม่รับโฟกัสเลย |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | คำบรรยายที่ตัวอักษร `~X~` ของมันส่งโฟกัสไปยัง `link` |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | ข้อความหนึ่งบรรทัด `value` ส่วน `password: True` แสดงเป็น `*` |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | `Label`, `InputLine` และปุ่มประวัติ (ถ้ามี) เรียงในแถวเดียว มี `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items` ส่วน `value` เป็นชุดบิต บิต *i* สำหรับรายการ *i* |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items` ส่วน `value` เป็นดัชนีของรายการที่เลือก |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command` ส่ง `ClickEvent` |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` และ `cursor` |

ตัวควบคุมแถวเดียว (`Label`, `InputLine`, `Field`, `StaticText`) สูงหนึ่งแถวโดยค่าเริ่มต้น จึงไม่ต้องเขียน `height: 1` ใต้ตัวควบคุมเหล่านี้

### ประวัติ

`history_id` บน `Field` เพิ่มปุ่ม `▐↓▌` ที่แสดงรายการบรรทัดที่เคยพิมพ์ลงในช่องที่มี id เดียวกัน OK บันทึกบรรทัดนั้นไว้ ส่วน ยกเลิก ไม่บันทึก id เป็นสตริงธรรมดาที่ใช้ร่วมกันระหว่างกล่องโต้ตอบต่าง ๆ:

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

GotoDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Go to"

    Field:
        id: target
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~D~irectory"
        label_width: 11
        history_id: "goto"
```

หากต้องการรายการตายตัวแทนประวัติ ให้กำหนด `choices` ของช่องจาก Python (`self.target.choices = ["/", "/tmp"]`)

## ปุ่ม

`buttons:` เลือกแถวปุ่มที่กล่องโต้ตอบแสดง:

| `buttons` | แถว | คำตอบ |
|---|---|---|
| `"ok"` | OK | `accept()` |
| `"ok-cancel"` (ค่าเริ่มต้น) | OK, ยกเลิก | `accept()`, `None` |
| `"ok-cancel-help"` | OK, ยกเลิก, วิธีใช้ | เหมือนข้างบน |
| `"yes-no"` | ใช่, ไม่ | `True`, `False` ส่วน Esc ได้ `None` |
| `"yes-no-cancel"` | ใช่, ไม่, ยกเลิก | `True`, `False`, `None` |
| `"none"` | ไม่มี | แล้วแต่ปุ่มของกล่องโต้ตอบเอง |

สำหรับปุ่มอื่น ๆ: เขียน `buttons: "none"` วางปุ่มของคุณเองไว้ใน [`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow) แล้วระบุไว้ใน `buttons_row` เพื่อให้ปุ่มเหล่านั้นอยู่ท้ายสุดของลำดับ Tab

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.commands import Help
from navml.widgets.dialog.dialog import Dialog

OverwriteQuery(Dialog):
    modal_width: 46
    modal_height: 8
    title: "File exists"
    prompt: "Overwrite the file?"
    buttons: "none"
    buttons_row: (overwrite, skip, cancel_all, helper)

    ButtonRow:
        anchors:
            left: 0
            right: 0
            bottom: 2

        Button:
            id: overwrite
            text: "~O~verwrite"
            default: True
            on_click: root.close("overwrite")

        Button:
            id: skip
            text: "~S~kip"
            on_click: root.close("skip")

        Button:
            id: cancel_all
            text: "Cancel"
            on_click: root.close(None)

        Button:
            id: helper
            text: "Help"
            command: Help
```

- `default: True` คือปุ่มที่ Enter กด ไม่ว่าโฟกัสจะอยู่ที่ใด
- `command:` ทำให้ปุ่มร้องขอคำสั่ง เหมือนที่ปุ่มคีย์บอร์ดของคำสั่งนั้นทำ แทนการส่งเหตุการณ์คลิก
- `prompt` คือข้อความเหนือแถวปุ่ม จะแสดงเฉพาะเมื่อไม่ว่าง

## การเรียกใช้กล่องโต้ตอบ

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) แสดงกล่องโต้ตอบและคืนคำตอบเมื่อกล่องปิด **ตัวจัดการเริ่มกล่องโต้ตอบแล้วคืนค่าทันที ไม่ await มันเลย** เพราะตัวจัดการถือลูปเหตุการณ์ที่ต้องใช้วาดกล่องโต้ตอบนั้นอยู่ `execute()` จะยกข้อยกเว้นถ้าคุณพยายามทำเช่นนั้น

```python
from navkit.commands import Command
from navkit.widget import Widget


class FindFiles(Command):
    title = "Find"


class Browser(Widget):
    async def on_find_files(self, event: FindFiles) -> bool:
        self.spawn(self.find())          # start it; do not await it here
        return True

    async def find(self) -> None:
        from mypackage.find_dialog import FindDialog

        answer = await FindDialog().execute(self.application)
        if answer is None:               # Cancel, Esc or the close icon
            return
        mask, case, hidden, where = answer
        ...
```

กล่องข้อความไม่ต้องมีเอกสารมาร์กอัปของตัวเอง:

```python
from navkit.i18n import tr
from navml.widgets import Dialog


async def confirm_delete(app, name: str) -> bool:
    answer = await Dialog(
        title=tr("Delete"),
        prompt=tr("Delete {name}?").format(name=name),
        buttons="yes-no",
    ).execute(app)
    return answer is True
```

## กล่องโต้ตอบที่สร้างใน Python ทำงานแบบไม่มีหน้าจอ

วิธีเดียวกันใช้ได้โดยไม่มีมาร์กอัปเลย ลูกของกล่องโต้ตอบคงเรขาคณิตที่ได้รับไว้:

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navml.widgets import CheckBoxes, Dialog, Field
from navigator.testing import FakeTerminal, Until, run_app


class AskName(Dialog):
    def __init__(self, **kwargs) -> None:
        super().__init__(title="Name", modal_width=40, modal_height=9, **kwargs)
        self.name_field = Field(parent=self, x=2, y=2, width=36, label_text="~N~ame", label_width=6)
        self.upper = CheckBoxes(parent=self, x=2, y=4, width=36, height=1, items=["~U~pper case"])

    def accept(self):
        text = self.name_field.value
        return text.upper() if self.upper.value & 1 else text


answers = []


async def ask(app: Application) -> None:
    answers.append(await AskName().execute(app))


app = Application(Widget(), terminal=FakeTerminal(60, 16))
run_app(app, [
    lambda app: app.spawn(ask(app)),
    *[KeyEvent(key=c, char=c) for c in "ada"],
    KeyEvent(key="u", alt=True),        # Alt+U ticks "Upper case"
    KeyEvent(key="enter"),              # the default button: OK
    Until(lambda app: answers),
])
assert answers == ["ADA"]
```

## การตรวจสอบความถูกต้อง

[`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) ถูกถามก่อนที่ OK จะปิดกล่องโต้ตอบ คืน False เพื่อให้กล่องค้างอยู่พร้อมสิ่งที่ผู้ใช้พิมพ์ไว้ และบอกเหตุผลเอง

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class PortDialog(Dialog):
    def valid(self) -> bool:
        text = self.port.value.strip()
        if text.isdigit() and 0 < int(text) < 65536:
            return True
        self.prompt = "A port is a number from 1 to 65535."
        self.port.entry.focus()
        return False

    def accept(self) -> Any:
        return int(self.port.value)
```

การถามก่อนปิดทิ้ง (Esc, ไอคอนปิด, การคลิกนอกกล่อง) คือ [`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) และ [`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close) ซึ่งเป็นคู่เดียวกับที่หน้าต่างมี (ดู [หน้าต่างและเมนู](10-windows-and-menus.md#การถามก่อนปิด))

จาก Python [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) ปิดกล่องโต้ตอบพร้อมคำตอบนั้น

## กฎสี่ข้อ

- **ตัวจัดการเริ่มกล่องโต้ตอบ ไม่รอมัน** ใช้ `self.spawn(self.work())` แล้วจึง `await dialog.execute()` ภายใน `work`
- **เรขาคณิตของกล่องโต้ตอบถูกผูกไว้** กำหนด `modal_width`/`modal_height` ห้ามกำหนด `width`/`height`: ขนาดที่เป็นค่าตายตัวจะถูกเขียนทับเป็นเต็มหน้าจอเมื่อกล่องโต้ตอบแสดง และการกำหนดค่าทับการผูกของคลาสฐานจะยกข้อยกเว้น
- **ตัวควบคุมของกล่องโต้ตอบที่สืบทอดมาอยู่หลังปุ่มของคลาสฐานในต้นไม้** `Dialog` ย้ายปุ่มของตัวเองไปท้ายลำดับ Tab ส่วนกล่องโต้ตอบที่มีปุ่มของตัวเองให้ระบุปุ่มเหล่านั้นใน `buttons_row`
- **เอฟเฟกต์อยู่ใน `mounted()` ไม่ใช่ `__init__`** เพราะกล่องโต้ตอบถูกถอดออกเมื่อปิด และการถอดนั้นทำลายเอฟเฟกต์ทิ้ง

## เลย์เอาต์

เลย์เอาต์จัดวางลูกของมัน ลูกจึงไม่ใช้ `x`/`y`/`anchors` ลูกแต่ละตัวขอพื้นที่ด้วยคำใบ้ในสไตล์: `basis` (จำนวนเซลล์) และ `grow` (สัดส่วนของพื้นที่ที่เหลือ ค่าเริ่มต้น 1)

```nml
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.layout.horizontal_layout import HorizontalLayout

TwoLists(HorizontalLayout):
    spacing: 1

    ListViewer:
        id: left
        style:
            basis: 20
            grow: 0

    ListViewer:
        id: right
```

`HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout` และ `StackLayout` อยู่ใน `navml/widgets/layout/`
