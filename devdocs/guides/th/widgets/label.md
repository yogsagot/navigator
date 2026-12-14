<!-- source: b17231b80132 -->
# Label

ป้าย (caption) ที่เป็นของตัวควบคุมที่อยู่ข้าง ๆ: `TLabel` ของ Turbo Vision ตัวอักษรที่ทำเครื่องหมายไว้ หรือการคลิกบนป้าย จะย้ายคีย์บอร์ดไปยังตัวควบคุมที่ `link` ของมันระบุ และป้ายจะสว่างขึ้นขณะที่ตัวควบคุมนั้นถือคีย์บอร์ดอยู่

![ป้ายสองป้ายข้างบรรทัดป้อนข้อมูลสองบรรทัดในกล่องโต้ตอบ](../../en/widgets/shots/label.svg)

## ในมาร์กอัป

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask for a user and a host.
LoginDialog(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Log in"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~U~ser"
        link: user

    InputLine:
        id: user
        x: 11
        y: 2
        anchors:
            right: 2

    Label:
        x: 2
        y: 4
        width: 8
        text: "~H~ost"
        link: host

    InputLine:
        id: host
        x: 11
        y: 4
        anchors:
            right: 2
```

`link` รับ `id` จากเอกสารเดียวกัน ป้ายกับบรรทัดของมันวางเคียงกันเป็นสิ่งที่พบบ่อยจนมีวิดเจ็ตของตัวเอง: [Field](field.md)

## ใน Python

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Log in", modal_width=40, modal_height=10)
    user = InputLine(parent=dialog, x=11, y=2, width=27, value="juris")
    host = InputLine(parent=dialog, x=11, y=4, width=27)
    Label(parent=dialog, x=2, y=2, width=8, text="~U~ser", link=user)
    Label(parent=dialog, x=2, y=4, width=8, text="~H~ost", link=host)
    return dialog
```

## พร็อพเพอร์ตี

| พร็อพเพอร์ตี | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `text` | `""` | ป้าย โดยมีช่วง `~A~` หนึ่งช่วงทำเครื่องหมายตัวอักษรที่ใช้ไปถึงมัน |
| `align` | `"left"` | `left`, `center` หรือ `right` |
| `link` | `None` | ตัวควบคุมที่ป้ายนี้เป็นของมัน ในมาร์กอัปคือ `id` จากเอกสารเดียวกัน |

## ปุ่ม

| ปุ่ม | ทำอะไร |
|---|---|
| Alt+ตัวอักษร | ย้ายคีย์บอร์ดไปยังตัวควบคุมที่ผูกไว้ โดยตัวอักษรคือตัวที่ `~` ทำเครื่องหมาย |

การคลิกบนป้ายก็ทำเช่นเดียวกัน ตัวป้ายเองไม่รับคีย์บอร์ดเลย

## ดูเพิ่มเติม

- [`Label` ในเอกสารอ้างอิงไลบรารี](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [กล่องโต้ตอบและตัวควบคุม](../09-dialogs-and-controls.md)
