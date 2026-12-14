<!-- source: c5da391243bf -->
# InputLine

ข้อความที่แก้ไขได้หนึ่งบรรทัดพร้อมเครื่องหมายแทรก (caret): `TInputLine` ของ Turbo Vision โดยปกติมันอยู่ในกล่องโต้ตอบ และมักอยู่ใน [Field](field.md) ซึ่งเพิ่มป้ายและปุ่มประวัติให้

![ช่องป้อนข้อมูลในกล่องโต้ตอบที่มีข้อความ "readme.txt"](../../en/widgets/shots/input-line.svg)

## ในมาร์กอัป

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask for a new name.
RenameDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Rename"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~N~ew name"
        link: new_name

    InputLine:
        id: new_name
        x: 13
        y: 2
        anchors:
            right: 2
        max_length: 255
```

`value` กำหนดค่าเริ่มต้นได้ แต่ไม่เคยถูกผูก: วิดเจ็ตกำหนดค่ามันทุกครั้งที่กดปุ่ม ให้ข้อความเริ่มต้นจาก Python (`dialog.new_name.value = "readme.txt"`) หรือเป็นคีย์เวิร์ดอาร์กิวเมนต์ของคอนสตรักเตอร์

## ใน Python

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Rename", modal_width=40, modal_height=8)
    name = InputLine(parent=dialog, x=13, y=2, width=25, value="readme.txt", max_length=255)
    Label(parent=dialog, x=2, y=2, width=10, text="~N~ew name", link=name)
    return dialog
```

อ่านข้อความกลับจาก `accept()` หรือหลังจากกล่องโต้ตอบให้คำตอบแล้ว: `name.value`

## พร็อพเพอร์ตี

| พร็อพเพอร์ตี | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `value` | `""` | ข้อความ กำหนดค่าเริ่มต้นได้ แต่ไม่เคยถูกผูก |
| `max_length` | `0` | ข้อความยาวที่สุดที่มันรับ `0` หมายถึงไม่จำกัด |
| `password` | `False` | แสดงทุกอักขระเป็น `*` และไม่คัดลอกสิ่งใดของมัน |

## ปุ่ม

| ปุ่ม | ทำอะไร |
|---|---|
| Left, Right, Home, End | ย้ายเครื่องหมายแทรก Ctrl+Left/Right ย้ายทีละคำ เมื่อกด Shift ด้วยจะเป็นการเลือก |
| Backspace, Delete | ลบอักขระหนึ่งตัว หรือส่วนที่เลือก |
| Ctrl+Insert, Ctrl+C | คัดลอกส่วนที่เลือก |
| Shift+Insert, Ctrl+V | วาง |
| Down | เปิดประวัติลงมา เมื่อบรรทัดมีประวัติ |

การกดเมาส์วางเครื่องหมายแทรกไว้ใต้ตัวชี้เมาส์ การลากจะเลือก และการดับเบิลคลิกจะเลือกหนึ่งคำ

## ดูเพิ่มเติม

- [`InputLine` ในเอกสารอ้างอิงไลบรารี](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [กล่องโต้ตอบและตัวควบคุม](../09-dialogs-and-controls.md)
