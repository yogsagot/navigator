<!-- source: c05477d6bb32 -->
# Button

กล่องที่กดได้ มีป้าย (caption) อยู่กึ่งกลางและมีเงาแบบครึ่งบล็อก: `TButton` ของ Turbo Vision ตามที่ DOS Navigator วาด `►` และ `◄` ทำเครื่องหมายปุ่มที่ Enter จะกด เมื่อถูกกด ปุ่มจะเรียกใช้ `command` ของมัน หรือส่ง (emit) เหตุการณ์คลิก

![กล่องโต้ตอบที่มีปุ่ม Browse อยู่ข้างฟิลด์ เหนือปุ่ม OK และ Cancel](../../en/widgets/shots/button.svg)

## ในมาร์กอัป

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Pick a directory to copy into.
TargetDialog(Dialog):
    modal_width: 50
    modal_height: 10
    title: "Copy"

    Field:
        id: target
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~T~o"
        label_width: 4

    Button:
        id: browse
        x: 2
        y: 4
        width: 14
        height: 2
        text: "~B~rowse..."
        on_click: root.close("browse")
```

ปุ่มสูงสองแถว (หน้าปุ่มและเงาของมัน) และกว้างกว่าหน้าปุ่มหนึ่งคอลัมน์ `on_click:` คือตัวจัดการ (handler) แบบบรรทัดเดียว ถ้าไม่มีบรรทัดนี้ การคลิกบนลูกที่มี `id` จะไปถึงครึ่งที่เป็น Python ในชื่อ `on_<id>_click`:

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## ใน Python

<!-- shot: 56x12 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=50, modal_height=10)
    target = Field(parent=dialog, x=2, y=2, width=46, label_text="~T~o", label_width=4)
    target.value = "/srv/backup/"
    Button("~B~rowse...", parent=dialog, x=2, y=4, width=14, height=2)
    return dialog
```

ปุ่มที่เรียกใช้คำสั่งแทนการส่งเหตุการณ์คลิกจะรับคำสั่งนั้นทาง `command=`: เป็นคลาสหรืออินสแตนซ์ของคำสั่ง ซึ่งถูกเรียกใช้แบบเดียวกับที่ปุ่มกดหรือรายการเมนูเรียกใช้

## พร็อพเพอร์ตี

| พร็อพเพอร์ตี | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `text` | `""` | ป้าย โดยมีช่วง `~A~` หนึ่งช่วงทำเครื่องหมายตัวอักษรที่ใช้กดปุ่ม |
| `default` | `False` | Enter กดปุ่มนี้จากที่ใดก็ได้ในกล่องโต้ตอบหรือไม่ มีได้หนึ่งปุ่มต่อกล่องโต้ตอบ |
| `command` | `None` | คลาสหรืออินสแตนซ์ของคำสั่งที่จะเรียกใช้เมื่อถูกกด ถ้าเป็น `None` จะส่งเหตุการณ์คลิกแทน |
| `flat` | `False` | วาดโดยไม่มีเงา หน้าปุ่มเต็มสี่เหลี่ยม: ปุ่มเล็กแถวเดียวข้างบรรทัด |
| `down` | `False` | วาดเป็นสถานะถูกกดหรือไม่: ขณะถูกกดค้างด้วยเมาส์หรือด้วย Space |

## เหตุการณ์และปุ่ม

| เหตุการณ์ | เมื่อใด |
|---|---|
| `ClickEvent` (`on_click`) | ถูกกดด้วย Enter, Space, Alt+ตัวอักษร ของมัน หรือการคลิก และไม่มี `command` |

| ปุ่ม | ทำอะไร |
|---|---|
| Enter, Space | กดปุ่ม สำหรับ Space การคลิกเกิดเมื่อปล่อยปุ่ม |
| Alt+ตัวอักษร | รับคีย์บอร์ดมาแล้วกด จากที่ใดก็ได้ในกล่องโต้ตอบ |
| Left, Up, Right, Down | ย้ายคีย์บอร์ดไปยังปุ่มข้างเคียงในแถว |

การคลิกเกิดเมื่อปล่อยปุ่มเมาส์เหนือปุ่ม คำแนะนำเครื่องมือ (tooltip) ของปุ่มบอกปุ่มบนคีย์บอร์ดที่ใช้กดมัน

## ดูเพิ่มเติม

- [`Button` ในเอกสารอ้างอิงไลบรารี](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [กล่องโต้ตอบและตัวควบคุม](../09-dialogs-and-controls.md), [เหตุการณ์ คำสั่ง และปุ่ม](../05-events-commands-keys.md)
