<!-- source: b45439e2b546 -->
# Spinner

เซลล์หนึ่งเซลล์ที่หมุนไปขณะที่งานดำเนินอยู่: สำหรับงานที่บอกไม่ได้ว่าจะจบเมื่อใด เพื่อไม่ให้กล่องที่แสดง *Reading file* ดูเหมือนโปรแกรมค้าง มันเดินหน้าเองทุก `interval` มิลลิวินาที ขณะที่อยู่บนหน้าจอ

![กล่องที่กำลังอ่านไฟล์ มีตัวหมุนหมุนอยู่ข้างข้อความ](../../en/widgets/shots/spinner.svg)

## ในมาร์กอัป

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.spinner import Spinner

#: Work of unknown length.
ReadingBox(Dialog):
    modal_width: 34
    modal_height: 5
    title: ""
    buttons: "none"

    Spinner:
        id: spinner
        x: 9
        y: 2
        width: 1
        height: 1

    StaticText:
        x: 11
        y: 2
        width: 20
        text: "Reading file"
```

## ใน Python

<!-- shot: 40x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.spinner import Spinner


def example() -> Dialog:
    dialog = Dialog(title="", buttons="none", modal_width=34, modal_height=5)
    Spinner(parent=dialog, x=9, y=2, width=1, height=1)
    StaticText(parent=dialog, x=11, y=2, width=20, text="Reading file")
    return dialog
```

มันเริ่มหมุนเมื่อถูกเมานต์และหยุดเมื่อถูกนำออก: ไม่มีอะไรต้องเริ่มหรือหยุดด้วยมือ ตั้ง `interval` เป็น `0` เพื่อให้มันหยุดนิ่ง หรือซ่อนมัน (`visible`) เมื่องานเสร็จ

## พร็อพเพอร์ตี

| พร็อพเพอร์ตี | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `interval` | `100` | จำนวนมิลลิวินาทีระหว่างเฟรม `0` หรือน้อยกว่าทำให้มันหยุดนิ่ง |
| `frame` | `0` | เฟรมที่กำลังแสดง มันนับขึ้นไปเรื่อย ๆ ไม่สิ้นสุด เซลล์แสดงค่ามอดุโลความยาวของชุดอักขระ |

| พร็อพเพอร์ตีสไตล์ | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `frames` | `auto` | อักขระที่มันหมุนผ่าน: `auto` และ `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) หรือ `ascii` |

ค่าของมันเองถูกกำหนดหลังการสร้าง (`spinner.interval = 0`) ไม่ได้ส่งเป็นคีย์เวิร์ด

## ดูเพิ่มเติม

- [`Spinner` ในเอกสารอ้างอิงไลบรารี](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md) สำหรับงานที่รู้ความยาว
- [Timer](timer.md) ซึ่งทำงานบนนาฬิกาเดียวกัน
