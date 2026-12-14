<!-- source: a743ccc0260b -->
# Modal

กล่องมีกรอบที่อยู่กับที่ ตรงกลางหน้าจอ ซึ่งยึดอินพุตทั้งหมดไว้จนกว่าจะปิด: กรอบ ชื่อเรื่อง และไอคอนปิดที่ [Dialog](dialog.md) ทุกตัวมี แต่ไม่มีปุ่มและคำตอบ ใช้สำหรับกล่องที่แสดงบางอย่างและถูกปิดลงด้วยโค้ด เช่น "โปรดรอ" ส่วนสิ่งใดที่ถามผู้ใช้ให้ใช้ `Dialog`

![กล่องโมดัลที่บอกว่ากำลังอ่านไดเรกทอรี](../../en/widgets/shots/modal.svg)

## ในมาร์กอัป

```nml
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText

#: Shown while a long read runs; taken down by code.
WaitBox(Modal):
    modal_width: 40
    modal_height: 6
    title: "Please wait"
    closable: False

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Reading /usr/share..."
```

ขนาดถูกผูกกับ `modal_width` และ `modal_height` และกล่องจะอยู่กึ่งกลาง: กำหนดค่าเหล่านั้น ห้ามกำหนด `width` และ `height` มิฉะนั้นกล่องจะถูกยืดเต็มหน้าจอเมื่อแสดง

## ใน Python

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

โมดัลไม่มี `execute()`: แสดงมันด้วย `overlay()` ของแอปพลิเคชัน และปิดมันลงด้วย `close()` ขณะที่มันแสดงอยู่ ปุ่มกดและการคลิกนอกกล่องจะไม่ไปถึงสิ่งใด และเมื่อปิด โฟกัสจะกลับไปยังที่เดิม

```python
from navkit.widget import Widget
from navml.widgets.dialog.modal import Modal


class Reader(Widget):
    async def on_read(self, event) -> bool:
        self.wait = self.application.overlay(Modal(title="Please wait", modal_width=40, modal_height=6))
        self.spawn(self._read())
        return True

    async def _read(self) -> None:
        ...                      # the long work, on a thread
        self.wait.close()        # take the box down
```

## พร็อพเพอร์ตี

| พร็อพเพอร์ตี | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `title` | `""` | อยู่กึ่งกลางขอบบน มีช่องว่างหนึ่งช่องทั้งสองข้าง |
| `modal_width`, `modal_height` | `50`, `10` | ขนาดที่กล่องขอ โดยกล่องอยู่กึ่งกลาง |
| `closable` | `True` | วาดมุม `[■]` หรือไม่ และการคลิกที่มุมนั้นปิดกล่องหรือไม่ |
| `first_focus` | `None` | ตัวควบคุมที่คีย์บอร์ดไปถึงก่อน หรือตัวแรกในลำดับ Tab |
| `help_topic` | `""` | สิ่งที่ F1 แสดงขณะที่คีย์บอร์ดอยู่ในกล่องนี้ |

พร็อพเพอร์ตีสไตล์: `border` (ค่าเริ่มต้น `double`) และส่วน (part) `::title` และ `::icon` โมดัลทอดเงา

## ปุ่ม

| ปุ่ม | ทำอะไร |
|---|---|
| Alt+ตัวอักษร | เปิดใช้งานตัวควบคุมที่ป้าย (caption) ของมันทำเครื่องหมายตัวอักษรนั้นด้วย `~` |

Tab และ Esc เป็นของ [Dialog](dialog.md) โมดัลเปล่า ๆ ปล่อยปุ่มเหล่านี้ให้ตัวควบคุมของมัน

## ดูเพิ่มเติม

- [`Modal` ในเอกสารอ้างอิงไลบรารี](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [กล่องโต้ตอบและตัวควบคุม](../09-dialogs-and-controls.md)
