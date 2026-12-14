<!-- source: bb334b16b18d -->
# Control

ฐานของทุกสิ่งที่กล่องโต้ตอบสามารถส่งคีย์บอร์ดเข้าไปได้: วิวที่รับโฟกัสได้ของ Turbo Vision `Control` คือ [Widget](widget.md) ที่รับโฟกัสเว้นแต่จะถูกปิดใช้งาน ตอบสนองต่อตัวอักษร `~X~` ของตน และรับพร็อพเพอร์ตีที่ประกาศไว้เป็นคีย์เวิร์ดอาร์กิวเมนต์ของคอนสตรักเตอร์ ให้สร้างคลาสย่อยจากมันเมื่อต้องการตัวควบคุมที่ไลบรารีไม่มี

![กล่องโต้ตอบที่มีตัวปรับจำนวนซึ่งสร้างบน Control และปุ่ม OK](../../en/widgets/shots/control.svg)

## ในมาร์กอัป

ครึ่งมาร์กอัปของตัวควบคุมประกาศว่ามันเก็บอะไร ส่วนวิธีวาดและสิ่งที่ปุ่มทำเป็นหน้าที่ของครึ่งที่เขียนด้วยมือ (`stepper.py` ข้าง `stepper.nml`):

```nml
from navml.widgets.dialog.control import Control

#: A number changed with the arrows, between two bounds.
Stepper(Control):
    class default_height: 1

    #: The caption, with its ~letter~.
    property text: ""
    property value: 1
    property minimum: 0
    property maximum: 99
```

เมื่อวางในกล่องโต้ตอบ มันก็เหมือนตัวควบคุมอื่น ๆ: `Stepper:` ที่มี `text: "~Q~uantity"`, `value: 3` แล้วลำดับ Tab ของกล่องโต้ตอบ ตัวอักษรของมัน และ `disabled` ก็ใช้งานได้ทันที

## ใน Python

<!-- shot: 40x10 -->
```python
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.screen import Surface
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.control import Control
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import draw_caption


class Stepper(Control):
    """A number changed with the arrows, between two bounds."""

    text: str = reactive("")
    value: int = reactive(1)
    minimum: int = reactive(0)
    maximum: int = reactive(99)

    parts = ("shortcut", "value")
    default_height = 1

    def render(self, surface: Surface) -> None:
        surface.fill(0, 0, self.width, self.height, " ", self.style)
        used = draw_caption(surface, 0, 0, self.text, self.style, self.part_style("shortcut"))
        surface.draw_text(used + 1, 0, f" ◄ {self.value:>2} ► ", self.part_style("value"))

    async def on_key(self, event: KeyEvent) -> bool:
        if self.inert:
            return False
        if event.key in ("left", "-"):
            self.value = max(self.minimum, self.value - 1)
        elif event.key in ("right", "plus"):
            self.value = min(self.maximum, self.value + 1)
        else:
            return False
        return True


def example() -> Dialog:
    dialog = Dialog(title="Order", buttons="none", modal_width=34, modal_height=8)
    Stepper(parent=dialog, x=3, y=2, width=24, text="~Q~uantity", value=3, maximum=10)
    Button("~O~K", parent=dialog, x=11, y=4, width=10, height=2, default=True)
    return dialog
```

`take_declared` คือสิ่งที่ทำให้ `Stepper(value=3)` ใช้ได้: ค่ารีแอคทีฟทุกตัวที่คลาสประกาศไว้เป็นคีย์เวิร์ด ตัวควบคุมแรกของกล่องโต้ตอบรับคีย์บอร์ด ภาพจึงแสดงตัวปรับจำนวนที่ได้รับโฟกัสอยู่

สไตล์ชีตกำหนดสไตล์ให้มันตามชื่อคลาส ส่วน (part) และสถานะของมัน (ตัวแปรของธีมเองทำให้มันเข้ากับรูปลักษณ์ของกล่องโต้ตอบ):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## สิ่งที่เพิ่มให้ Widget

| ชื่อ | คืออะไร |
|---|---|
| `accepts_focus` | แอตทริบิวต์ของคลาส: จะรับคีย์บอร์ดหรือไม่หากเปิดใช้งาน เป็น `False` สำหรับ [Label](label.md) |
| `disabled` | นำมันออกจากลำดับ Tab และทำให้เป็นสีเทา `inert` เป็นจริงขณะที่มันหรือบรรพบุรุษตัวใดถูกปิดใช้งาน |
| `can_focus` | ผูกกับ `accepts_focus and not inert`: อ่านได้ อย่ากำหนดค่าให้มัน |
| `key` | สิ่งที่มันแก้ไข ตามชื่อ สำหรับหน้าที่เติมค่าเริ่มต้นและรวบรวมตัวควบคุมของตนด้วยชื่อนี้ |
| `shortcut` | ค่าที่คำนวณ: `~ตัวอักษร~` ของ `text` ของมัน เป็นตัวพิมพ์เล็ก หรือ `""` |
| `shortcut_match(letter)` | ตัวอักษรนั้นมาถึงมันในตอนนี้หรือไม่ |
| `activate(letter)` | สิ่งที่ตัวอักษรทำ: ให้โฟกัส เว้นแต่คลาสย่อยจะกำหนดเพิ่ม (ปุ่มจะถูกกด) |
| `on_mouse_click` | ให้โฟกัสเมื่อกดปุ่มซ้าย และไม่อ้างสิทธิ์อะไร: ให้เรียกมันก่อนจากเมธอดที่เขียนทับ (override) |

`parse_shortcut("~O~K")` ให้ผล `("OK", 0, "o")` ส่วน `shortcut_runs` และ `draw_caption` วาดป้าย (caption) พร้อมตัวอักษรที่ไฮไลต์ในการเรียกครั้งเดียว

## ดูเพิ่มเติม

- [`Control` ในเอกสารอ้างอิงไลบรารี](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md) ตัวควบคุมที่อยู่เบื้องหลังช่องทำเครื่องหมายและปุ่มตัวเลือก
- [Widget](widget.md) และ [กล่องโต้ตอบและตัวควบคุม](../09-dialogs-and-controls.md)
