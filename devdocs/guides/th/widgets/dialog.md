<!-- source: 1cf80c3f3072 -->
# Dialog

กล่องแบบโมดัล (modal) ที่มีกรอบ อยู่กึ่งกลาง มีแถวปุ่มและคำตอบ: `TDialog` ของ Turbo Vision ตัวควบคุมอื่นทุกตัวในโชว์รูมวิดเจ็ตนี้มักอยู่ในกล่องโต้ตอบ กล่องโต้ตอบคือ [Modal](modal.md) ที่มีปุ่ม

![กล่องโต้ตอบที่ถามว่าจะลบไฟล์หรือไม่ พร้อมปุ่ม Yes และ No](../../en/widgets/shots/dialog.svg)

## ในมาร์กอัป

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Ask before erasing a file.
EraseDialog(Dialog):
    modal_width: 44
    modal_height: 10
    title: "Erase"
    buttons: "yes-no"
    help_topic: "file-operations.md#erase"

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Erase readme.txt?"

    CheckBoxes:
        id: options
        x: 2
        y: 4
        height: 1
        anchors:
            right: 2
        items: ["~W~ipe the contents first"]
```

## ใน Python

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="Erase", buttons="yes-no", modal_width=44, modal_height=10)
    StaticText(parent=dialog, x=2, y=2, width=40, text="Erase readme.txt?")
    CheckBoxes(parent=dialog, x=2, y=4, width=40, height=1, items=["~W~ipe the contents first"])
    return dialog
```

## การเรียกใช้และการอ่านคำตอบ

`execute(app)` แสดงกล่องโต้ตอบและให้คำตอบเมื่อมันปิด ตัวจัดการ (handler) ไม่เคยรอ (await) มัน: ตัวจัดการจะเริ่มงาน (task) ที่รอมันแทน มิฉะนั้นลูปเฟรมจะติดตาย (deadlock)

```python
from navkit.widget import Widget
from navml.widgets.dialog.dialog import Dialog


class Files(Widget):
    async def on_erase(self, event) -> bool:
        self.spawn(self._erase())            # start it; do not await it here
        return True

    async def _erase(self) -> None:
        dialog = Dialog(title="Erase", prompt="Erase readme.txt?", buttons="yes-no")
        if await dialog.execute(self.application):
            ...                              # Yes
```

สิ่งที่มันตอบขึ้นอยู่กับแถวปุ่ม OK ตอบสิ่งที่ `accept()` คืนค่ามา:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## พร็อพเพอร์ตี

| พร็อพเพอร์ตี | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `title` | `""` | ป้ายบนขอบด้านบน |
| `buttons` | `"ok-cancel"` | แถวปุ่ม: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` หรือ `none` |
| `prompt` | `""` | ข้อความหนึ่งบรรทัดเหนือปุ่ม |
| `modal_width`, `modal_height` | `50`, `10` | ขนาดที่มันขอ โดยจะอยู่กึ่งกลาง |
| `first_focus` | `None` | ตัวควบคุมที่แป้นพิมพ์ไปถึงเป็นตัวแรก |
| `help_topic` | `""` | สิ่งที่ F1 แสดงขณะที่แป้นพิมพ์อยู่ในกล่องนี้ |
| `closable` | `True` | จะวาดมุม `[■]` และให้มันปิดกล่องหรือไม่ |
| `close_on_outside_click` | `False` | การคลิกนอกกล่องจะยกเลิกมันหรือไม่ เช่นเดียวกับ Esc |
| `buttons_row` | ของมันเอง | ปุ่มของกล่องโต้ตอบเอง อยู่ท้ายสุดในลำดับ Tab ระบุปุ่มของคุณเองพร้อม `buttons: "none"` |

| คำตอบ | แถว |
|---|---|
| `accept()` / `None` | OK / Cancel หรือ Esc |
| `True` / `False` / `None` | Yes / No / Cancel หรือ Esc |

## ปุ่ม

| ปุ่ม | ทำอะไร |
|---|---|
| Tab, Shift+Tab | ตัวควบคุมถัดไปหรือก่อนหน้า ปุ่มของกล่องโต้ตอบมาเป็นลำดับสุดท้าย |
| Alt+ตัวอักษร | ตัวควบคุมที่ป้ายทำเครื่องหมายตัวอักษรนั้นด้วย `~` |
| Enter | ปุ่มเริ่มต้น (OK, Yes) |
| Esc | ยกเลิก: กล่องโต้ตอบตอบ `None` |

## ดูเพิ่มเติม

- [`Dialog` ในเอกสารอ้างอิงไลบรารี](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [กล่องโต้ตอบและตัวควบคุม](../09-dialogs-and-controls.md)
