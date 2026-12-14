<!-- source: 579f523063ca -->
# GridLayout

วิดเจ็ตลูกในช่องขนาดเท่ากัน กว้างเป็นจำนวนคอลัมน์ที่กำหนดตายตัว เติมทีละแถว มันไม่วาดอะไรเอง: มันเพียงจัดวางลูกของมัน ดังนั้นที่นี่จึงแสดงมันขณะถือแป้นตัวเลขที่ทำจากปุ่มในกล่องโต้ตอบ

![กล่องโต้ตอบที่มีปุ่มเก้าปุ่มในตารางสามคูณสาม](../../en/widgets/shots/grid-layout.svg)

## ในมาร์กอัป

ลูกไม่รับ `x`, `y` หรือขนาด: เลย์เอาต์ให้ช่องแก่ลูกทุกตัว ส่วนตัวเลย์เอาต์เองถูกวางเหมือนลูกตัวอื่น ๆ ของกล่องโต้ตอบ

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout

#: A keypad.
KeypadDialog(Dialog):
    modal_width: 34
    modal_height: 14
    title: "Keypad"
    buttons: "ok"

    GridLayout:
        id: keys
        x: 2
        y: 2
        width: 30
        height: 8
        columns: 3
        spacing: 1

        Button:
            text: "~7~"
        Button:
            text: "~8~"
        Button:
            text: "~9~"
        Button:
            text: "~4~"
        Button:
            text: "~5~"
        Button:
            text: "~6~"
        Button:
            text: "~1~"
        Button:
            text: "~2~"
        Button:
            text: "~3~"
```

## ใน Python

<!-- shot: 40x16 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout


def example() -> Dialog:
    dialog = Dialog(title="Keypad", buttons="ok", modal_width=34, modal_height=14)
    keys = GridLayout(parent=dialog, x=2, y=2, width=30, height=8, columns=3, spacing=1)
    for digit in "789456123":
        Button(f"~{digit}~", parent=keys)
    return dialog
```

ลูกที่เพิ่มภายหลัง (`keys.add(...)`) หรือลูกที่ถูกซ่อน (`button.visible = False`) ทำให้ตัวที่เหลือจัดเรียงใหม่: ลูกที่ถูกซ่อนไม่ได้รับช่อง

## พร็อพเพอร์ตี

| พร็อพเพอร์ตี | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `columns` | `1` | จำนวนช่องต่อหนึ่งแถว จำนวนแถวมีเท่าที่ลูกที่มองเห็นได้ต้องการ |
| `spacing` | `0` | จำนวนเซลล์ว่างระหว่างสองคอลัมน์ และระหว่างสองแถว |

ทุกคอลัมน์กว้างเท่ากันและทุกแถวสูงเท่ากัน เซลล์ที่เหลือจากการแบ่งจะตกเป็นของคอลัมน์และแถวสุดท้าย ไม่มีการคร่อมช่อง (span) และไม่มีขนาดรายคอลัมน์ และคำใบ้ `basis` และ `grow` ของลูกจะถูกละเว้น

## ดูเพิ่มเติม

- [`GridLayout` ในเอกสารอ้างอิงไลบรารี](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [กล่องโต้ตอบและตัวควบคุม](../09-dialogs-and-controls.md#เลย์เอาต์)
