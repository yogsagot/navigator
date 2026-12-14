<!-- source: 61af99a2ba22 -->
# VerticalLayout

ลูกเรียงต่อกันลงมา จากบนลงล่าง แต่ละตัวกว้างเท่ากับเลย์เอาต์ เลย์เอาต์คำนวณความสูงของลูกทุกตัวเอง ลูกของมันจึงไม่รับ `y`, `height` หรือ `anchors`: แต่ละตัวขอพื้นที่ด้วยคำใบ้สไตล์ (style hint) `basis` และ `grow` เลย์เอาต์ไม่วาดสิ่งใดเอง

![คอลัมน์ของบรรทัดป้อนข้อมูลที่มีป้าย และแถวของปุ่มที่ด้านล่าง](../../en/widgets/shots/vertical-layout.svg)

## ในมาร์กอัป

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.layout.vertical_layout import VerticalLayout

#: A column of captions and lines, then a row of buttons kept at the foot.
ConnectDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Connect"
    buttons: "none"

    VerticalLayout:
        x: 2
        y: 1
        anchors:
            right: 2
            bottom: 1

        Label:
            text: "~H~ost"
            link: host
            style:
                basis: 1
                grow: 0

        InputLine:
            id: host
            style:
                basis: 1
                grow: 0

        Label:
            text: "~U~ser"
            link: user
            style:
                basis: 1
                grow: 0

        InputLine:
            id: user
            style:
                basis: 1
                grow: 0

        #: Nothing in it: it takes the rows left over.
        Label:

        HorizontalLayout:
            spacing: 2
            justify: "center"
            style:
                basis: 2
                grow: 0

            Button:
                text: "~C~onnect"
                default: True
                style:
                    basis: 12
                    grow: 0

            Button:
                text: "Cancel"
                style:
                    basis: 10
                    grow: 0
```

ลูกทุกตัวมี basis ตายตัวและ `grow: 0` ยกเว้นป้ายที่ว่างเปล่า ซึ่งใช้พื้นที่ที่เหลือ: ทำให้กล่องโต้ตอบสูงขึ้นแล้วปุ่มจะยังอยู่ที่ด้านล่าง เลย์เอาต์ซ้อนในเลย์เอาต์คือวิธีสร้างกล่องจากแถวและคอลัมน์

## ใน Python

<!-- shot: 46x14 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.layout.vertical_layout import VerticalLayout

FIXED = {"basis": 1, "grow": 0}


def example() -> Dialog:
    dialog = Dialog(title="Connect", modal_width=40, modal_height=12, buttons="none")
    column = VerticalLayout(parent=dialog, x=2, y=1, width=36, height=9)
    for caption, value in (("~H~ost", "example.org"), ("~U~ser", "guest")):
        line = InputLine(value=value, inline_style=FIXED)
        Label(parent=column, text=caption, link=line, inline_style=FIXED)
        column.add(line)
    Label(parent=column)                                      # grows: the rest
    buttons = HorizontalLayout(parent=column, spacing=2, justify="center",
                               inline_style={"basis": 2, "grow": 0})
    Button("~C~onnect", parent=buttons, default=True, inline_style={"basis": 12, "grow": 0})
    Button("Cancel", parent=buttons, inline_style={"basis": 10, "grow": 0})
    return dialog
```

## พร็อพเพอร์ตี

| พร็อพเพอร์ตี | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `spacing` | `0` | แถวว่างระหว่างลูกสองตัวที่มองเห็น |
| `justify` | `"start"` | `start`, `center` หรือ `end`: ตำแหน่งที่ลูกอยู่เมื่อไม่มีตัวใดขยายและลูกไม่เต็มคอลัมน์ |

ลูกแต่ละตัวมีคำใบ้สไตล์สองตัว ซึ่งเลย์เอาต์เป็นผู้อ่าน:

| คำใบ้ | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `basis` | `0` | จำนวนแถวที่ลูกขอ ซึ่งได้รับก่อน ตามลำดับ |
| `grow` | `1` | น้ำหนักของมันในพื้นที่ที่เหลือหลังจากทุก basis ได้รับแล้ว `0` คงมันไว้ที่ basis ของมัน |

ลูกที่ซ่อนอยู่ไม่ได้พื้นที่และไม่ได้ระยะห่าง ดังนั้นการซ่อนลูกตัวหนึ่งจะปิดช่องว่างนั้น ลูกที่ไม่เหลือแถวเลยจะถูกจำกัดให้เป็นศูนย์แถว แทนที่จะบีบลูกที่อยู่ก่อนหน้า

## ดูเพิ่มเติม

- [`VerticalLayout` ในเอกสารอ้างอิงไลบรารี](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [กล่องโต้ตอบและตัวควบคุม](../09-dialogs-and-controls.md#เลย์เอาต์)
