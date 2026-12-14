<!-- source: 54ae5f94b021 -->
# ColorSelector

ตารางสี่คูณสี่ของสิบหกสีของ PC โดยเลือกไว้หนึ่งสี: `TColorSelector` ของ Turbo Vision คู่ของมันคือ `ColorDisplay` ซึ่งแสดงตัวอย่างข้อความในสีที่กำลังเลือก *ตัวเลือก > สี* ใน Navigator สร้างจากวิดเจ็ตทั้งสองนี้

![ตัวเลือกสีพื้นหน้าและสีพื้นหลัง พร้อมตัวอย่างข้อความในคู่สีที่เลือก](../../en/widgets/shots/color-selector.svg)

## ในมาร์กอัป

`color` คือดัชนีใน `COLORS` ซึ่งเป็นชื่อสิบหกสีตามลำดับในไบต์แอตทริบิวต์ `ColorDisplay` ที่ผูกกับตัวเลือกสีสองตัวจะเปลี่ยนตามเมื่อตัวเลือกสีเปลี่ยน:

```nml
from navkit.style import Style
from navkit.stylesheet import COLOR_NAMES
from navml.widgets.dialog.color_selector import COLORS, ColorDisplay, ColorSelector
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label

#: Pick a pair of colours.
ColoursDialog(Dialog):
    modal_width: 36
    modal_height: 14
    title: "Colours"

    Label:
        x: 2
        y: 2
        width: 12
        text: "~F~oreground"
        link: fore

    ColorSelector:
        id: fore
        x: 2
        y: 3
        width: 12
        height: 4
        color: 14

    Label:
        x: 18
        y: 2
        width: 12
        text: "~B~ackground"
        link: back

    ColorSelector:
        id: back
        x: 18
        y: 3
        width: 12
        height: 4
        color: 1

    ColorDisplay:
        x: 2
        y: 8
        width: 28
        height: 1
        sample: Style(fg=COLOR_NAMES[COLORS[max(0, fore.color)]], bg=COLOR_NAMES[COLORS[max(0, back.color)]])
```

## ใน Python

<!-- shot: 42x16 -->
```python
from navkit.reactive import bind
from navkit.style import Style
from navkit.stylesheet import COLOR_NAMES
from navml.widgets.dialog.color_selector import COLORS, ColorDisplay, ColorSelector
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Colours", modal_width=36, modal_height=14)
    fore = ColorSelector(parent=dialog, x=2, y=3, width=12, height=4, color=COLORS.index("yellow"))
    back = ColorSelector(parent=dialog, x=18, y=3, width=12, height=4, color=COLORS.index("blue"))
    Label(parent=dialog, x=2, y=2, width=12, text="~F~oreground", link=fore)
    Label(parent=dialog, x=18, y=2, width=12, text="~B~ackground", link=back)
    sample = ColorDisplay(parent=dialog, x=2, y=8, width=28, height=1)
    sample.sample = bind(lambda _: Style(fg=COLOR_NAMES[COLORS[max(0, fore.color)]],
                                          bg=COLOR_NAMES[COLORS[max(0, back.color)]]))
    return dialog
```

ตัวเลือกสีกว้างสิบสองคอลัมน์ (สี่ช่อง ช่องละสาม) สูงสี่แถว `choose(index)` คือสิ่งที่ปุ่มกดหรือการคลิกทำ `color` เป็น `-1` เมื่อสิ่งที่ผู้เรียกถืออยู่ไม่ใช่สีใดในสิบหกสี และเมื่อนั้นจะไม่มีช่องใดถูกทำเครื่องหมาย

## พร็อพเพอร์ตี

| วิดเจ็ต | พร็อพเพอร์ตี | ค่าเริ่มต้น | คืออะไร |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | ดัชนีของสีที่เลือกใน `COLORS` หรือ `-1` ถ้าไม่มี |
| `ColorDisplay` | `sample` | `Style()` | สไตล์ที่ใช้วาดตัวอย่าง |
| `ColorDisplay` | `text` | `" Text "` | สิ่งที่แสดง วนซ้ำไปทั่วพื้นที่แสดงผล (ถูกแปล) |

สีถูกวาดตามชื่อ ดังนั้น `blue` คือสิ่งที่เทอร์มินัล หรือพาเลตที่ตรึงไว้ วาดเป็นสีน้ำเงิน `ColorDisplay` ไม่รับคีย์บอร์ดเลย

## ปุ่ม

| ปุ่ม | ทำอะไร |
|---|---|
| Left, Right | สีก่อนหน้าหรือสีถัดไป โดยวนกลับ |
| Up, Down | ขึ้นหรือลงหนึ่งแถว เมื่อพ้นขอบจะไปยังคอลัมน์ถัดไป ดังนั้นการกดปุ่มค้างไว้จะไล่ผ่านทุกสี |

การคลิกเลือกช่องที่อยู่ใต้ตัวชี้เมาส์ การวางเมาส์เหนือช่องจะแสดงชื่อของสี

## ดูเพิ่มเติม

- [`ColorSelector` ในเอกสารอ้างอิงไลบรารี](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [สไตล์ชีต](../06-stylesheets.md)
