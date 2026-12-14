<!-- source: c5561b764015 -->
# HorizontalLayout

ลูกเรียงเคียงกัน จากซ้ายไปขวา แต่ละตัวสูงเท่ากับเลย์เอาต์ เลย์เอาต์คำนวณความกว้างของลูกทุกตัวเอง ลูกของมันจึงไม่รับ `x`, `width` หรือ `anchors`: แต่ละตัวขอพื้นที่ด้วยคำใบ้สไตล์ (style hint) `basis` และ `grow` เลย์เอาต์ไม่วาดสิ่งใดเอง

![แถวค้นหา: ป้าย บรรทัดป้อนข้อมูลที่ใช้พื้นที่ที่เหลือ และปุ่ม](../../en/widgets/shots/horizontal-layout.svg)

## ในมาร์กอัป

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout

#: A search row: the label and the button keep their size, the input line takes the rest.
SearchDialog(Dialog):
    modal_width: 50
    modal_height: 9
    title: "Search"
    buttons: "ok-cancel"

    HorizontalLayout:
        x: 2
        y: 2
        height: 1
        spacing: 1
        anchors:
            right: 2

        Label:
            text: "~F~ind"
            link: pattern
            style:
                basis: 5
                grow: 0

        InputLine:
            id: pattern

        Button:
            text: "~N~ext"
            flat: True
            style:
                basis: 10
                grow: 0
```

ยืดกล่องโต้ตอบให้กว้างขึ้น แล้วจะมีเพียงบรรทัดป้อนข้อมูลที่ขยายตาม ลูกที่ไม่ได้ระบุอะไรจะมี `grow: 1` และแบ่งพื้นที่ที่เหลือเท่า ๆ กันกับพี่น้องของมัน กฎในสไตล์ชีตระบุสิ่งนี้ให้ทั้งคลาสได้ในครั้งเดียว: `Dialog Button { basis: 10; grow: 0 }`

ลูกทุกตัวสูงเท่ากับเลย์เอาต์ แถวนี้สูงหนึ่งแถว ปุ่มจึงเป็น `flat` เพราะเงาของปุ่มต้องใช้แถวที่สอง

## ใน Python

<!-- shot: 56x11 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=50, modal_height=9)
    row = HorizontalLayout(parent=dialog, x=2, y=2, width=46, height=1, spacing=1)
    pattern = InputLine(value="*.py")
    Label(parent=row, text="~F~ind", link=pattern, inline_style={"basis": 5, "grow": 0})
    row.add(pattern)
    Button("~N~ext", parent=row, flat=True, inline_style={"basis": 10, "grow": 0})
    return dialog
```

บนวิดเจ็ตที่สร้างไว้แล้ว `merge_style({"basis": 10, "grow": 0})` จะเพิ่มคำใบ้เข้าไปในสิ่งที่มันมีอยู่

## พร็อพเพอร์ตี

| พร็อพเพอร์ตี | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `spacing` | `0` | ช่องว่างระหว่างลูกสองตัวที่มองเห็น |
| `justify` | `"start"` | `start`, `center` หรือ `end`: ตำแหน่งที่ลูกอยู่เมื่อไม่มีตัวใดขยายและลูกไม่เต็มแถว |

ลูกแต่ละตัวมีคำใบ้สไตล์สองตัว ซึ่งเลย์เอาต์เป็นผู้อ่าน:

| คำใบ้ | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `basis` | `0` | จำนวนช่องที่ลูกขอ ซึ่งได้รับก่อน ตามลำดับ |
| `grow` | `1` | น้ำหนักของมันในพื้นที่ที่เหลือหลังจากทุก basis ได้รับแล้ว `0` คงมันไว้ที่ basis ของมัน |

ลูกที่ซ่อนอยู่ไม่ได้พื้นที่และไม่ได้ระยะห่าง การเปลี่ยนสไตล์หรือการซ่อนลูกตัวหนึ่งจะจัดเรียงตัวที่เหลือใหม่

## ดูเพิ่มเติม

- [`HorizontalLayout` ในเอกสารอ้างอิงไลบรารี](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [กล่องโต้ตอบและตัวควบคุม](../09-dialogs-and-controls.md#เลย์เอาต์)
