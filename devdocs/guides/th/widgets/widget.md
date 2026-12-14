<!-- source: c7cb46934b2d -->
# Widget

คลาสฐานของ navkit ซึ่งทุกสิ่งบนหน้าจอเป็น: สี่เหลี่ยมในพาเรนต์ของมัน มีลูก มีสไตล์จากสไตล์ชีต และมี `render` ที่วาดมัน วิดเจ็ตของคุณเองคือคลาสย่อยที่ประกาศสถานะเป็นฟิลด์ `reactive` และวาดฟิลด์เหล่านั้น สิ่งใดก็ตามที่เปลี่ยนฟิลด์หนึ่งจะทำให้มันวาดใหม่

![มาตรวัดระดับสามตัวที่วาดโดยวิดเจ็ตของตัวเอง: CPU, Memory และ Disk](../../en/widgets/shots/widget.svg)

## ในมาร์กอัป

เอกสารที่รูทไม่มีคลาสฐาน `Name:` จะสืบทอดจาก `Widget` มาร์กอัปสร้างวิดเจ็ตจากวิดเจ็ตอื่น ส่วนวิดเจ็ตที่วาดตัวเองจะทำใน `render` ของครึ่งที่เขียนด้วยมือ

```nml
from navml.widgets.dialog.static_text import StaticText

#: A status line: a message on the left, the time on the right.
StatusLine:
    class default_height: 1

    #: What it says.
    property message: ""
    #: The time, as it is shown.
    property clock: "12:00"

    style:
        fg: black
        bg: cyan

    StaticText:
        x: 1
        width: max(0, parent.width - 8)
        height: 1
        text: root.message

    StaticText:
        x: max(0, parent.width - 6)
        width: 5
        height: 1
        text: root.clock
```

## ใน Python

<!-- shot: 32x3 -->
```python
from navkit.reactive import reactive
from navkit.screen import Surface
from navkit.widget import Widget


class Level(Widget):
    """A caption and how full something is, as a bar."""

    caption: str = reactive("")
    value: int = reactive(0)          # out of 100

    #: The filled part of the bar, for a sheet to colour apart.
    parts = ("bar",)
    #: One row, unless whoever places it says more.
    default_height = 1

    def render(self, surface: Surface) -> None:
        room = max(0, self.width - 14)
        filled = room * min(100, max(0, self.value)) // 100
        surface.fill(0, 0, self.width, self.height, " ", self.style)
        surface.draw_text(0, 0, self.caption, self.style, 8)
        surface.fill(8, 0, filled, 1, "█", self.part_style("bar"))
        surface.fill(8 + filled, 0, room - filled, 1, "·", self.style)
        surface.draw_text(self.width - 5, 0, f"{self.value:3d}%", self.style)


def example() -> Widget:
    board = Widget()
    for row, (caption, value) in enumerate((("CPU", 37), ("Memory", 64), ("Disk", 91))):
        level = Level(parent=board)
        level.caption, level.value = caption, value
        level.pin_rect(0, row, 32, 1)
    return board
```

คลาสย่อยของ `Widget` ธรรมดารับเฉพาะคีย์เวิร์ดของคลาสฐาน (ตำแหน่งและขนาด, `parent`, `inline_style`): ฟิลด์รีแอคทีฟของมันเองจะถูกกำหนดค่าหลังจากสร้างแล้ว คอมโพเนนต์มาร์กอัปและ [Control](control.md) รับฟิลด์ของตัวเองเป็นคีย์เวิร์ดได้ด้วย `Widget` ธรรมดาจัดลูกของมันให้เต็มขนาดของตัวเอง เว้นแต่ด้านใดด้านหนึ่งถูกผูกไว้: `pin_rect` ผูกทั้งสี่ด้าน

สไตล์ชีตกำหนดสไตล์ให้คลาสใหม่ตามชื่อของมัน และส่วน (part) ของมันหลัง `::`:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

ข้อความวาดด้วย `draw_text` หรือ `draw_runs` ห้ามวาดทีละช่อง เพื่อให้ภาษาฮีบรูและอาหรับออกมาตามลำดับที่ถูกต้อง

## สิ่งที่คลาสย่อยใช้

| ชื่อ | คืออะไร |
|---|---|
| `x`, `y`, `width`, `height` | ตำแหน่งของมันในพาเรนต์ ผูกค่าเหล่านี้ (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`) เพื่อคงไว้ |
| `visible` | มันและลูกของมันถูกวาดและเข้าถึงได้หรือไม่ |
| `can_focus` | มันรับแป้นพิมพ์หรือไม่ `focus()` ให้แป้นพิมพ์แก่มัน |
| `tooltip` | สิ่งที่แสดงเมื่อเมาส์พักอยู่บนมัน `tooltip_at(x, y)` สำหรับวิดเจ็ตที่วาดหลายสิ่ง |
| `inline_style`, `merge_style()` | การประกาศสไตล์ของมันเอง ซึ่งอยู่เหนือของสไตล์ชีต `style` คำนวณจากทั้งสอง |
| `parts`, `part_style(name, **states)` | ชิ้นส่วนที่มันวาดด้วยลักษณะของตัวเอง และลักษณะของแต่ละชิ้นในแต่ละสถานะ |
| `default_height` | ความสูงของมันเมื่อไม่มีการกำหนด |
| `render(surface)` | วาดมัน ในพิกัดของมันเอง |
| `mounted()`, `unmounting()` | เมื่อมันเข้าร่วมทรีที่ทำงานอยู่และเมื่อออกจากทรี: เอฟเฟกต์และตัวจับเวลาเริ่มและหยุดที่นี่ |
| `on_key`, `on_mouse_click`, `on_<event>` | ตัวจัดการ ทั้งหมดเป็น `async` และ `True` หมายถึงจัดการแล้ว |
| `keys` | ตารางปุ่ม `{"ctrl+s": Save}` |
| `add(child)`, `remove(child)` | ลูกของมัน |
| `emit(event)` | ส่งเหตุการณ์ขึ้นไปยังมันและบรรพบุรุษของมัน |

## ดูเพิ่มเติม

- [`Widget` ในเอกสารอ้างอิงไลบรารี](../../../reference/navkit/widget.md#widget)
- [Control](control.md) ฐานของทุกสิ่งที่กล่องโต้ตอบให้โฟกัสได้
- [วิดเจ็ตจาก Python](../11-widgets-from-python.md) และ [สไตล์ชีต](../06-stylesheets.md)
