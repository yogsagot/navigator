<!-- source: 78e589ee2582 -->
# ProgressBar

แถบที่เต็มขึ้นเรื่อย ๆ ตามงานที่ทำเสร็จ: `value` จาก `total` วาดด้วยอักขระมาตรวัดของ DOS Navigator คือ `█` สำหรับส่วนที่เสร็จแล้วและ `▒` สำหรับส่วนที่เหลือ มันยาวเท่าที่ผู้วางกำหนด ส่วนเปอร์เซ็นต์หรือตัวนับข้าง ๆ เป็นหน้าที่ของคุณที่จะเขียนเอง

![กล่องโต้ตอบที่กำลังคัดลอกไฟล์ แถบเต็มสองในห้า และมี 40% อยู่ใต้แถบ](../../en/widgets/shots/progress-bar.svg)

## ในมาร์กอัป

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.progress_bar import ProgressBar

#: How far a copy has got.
CopyProgress(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Copying"
    buttons: "none"

    #: Bytes copied so far, and how many there are.
    property done: 0
    property size: 0

    StaticText:
        y: 2
        anchors:
            left: 2
            right: 2
        text: "readme.txt"

    ProgressBar:
        id: bar
        y: 4
        anchors:
            left: 2
            right: 2
        value: root.done
        total: root.size

    StaticText:
        y: 5
        anchors:
            left: 2
            right: 2
        align: "center"
        text: "%d%%" % bar.percent
```

ผูก `value` และ `total` กับสิ่งที่นับงาน แถบจะวาดใหม่ทุกครั้งที่ค่าใดค่าหนึ่งเปลี่ยน

## ใน Python

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.progress_bar import ProgressBar


def example() -> Dialog:
    dialog = Dialog(title="Copying", buttons="none", modal_width=40, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=36, text="readme.txt")
    bar = ProgressBar(parent=dialog, x=2, y=4, width=36)
    bar.total = 2_000_000                     # its own values are assigned, not passed
    bar.value = 800_000                       # from the worker's progress, as it goes
    StaticText(parent=dialog, x=2, y=5, width=36, align="center", text=f"{bar.percent}%")
    return dialog
```

งานที่ทำบนเธรดรายงานผลลงในฟิลด์ธรรมดา ให้คัดลอกค่าเหล่านั้นเข้า `value` บนลูปเหตุการณ์ (ด้วยตัวจับเวลา หรือเหตุการณ์ที่โพสต์เข้ามา) ห้ามทำจากเธรดโดยตรง

## พร็อพเพอร์ตี

| พร็อพเพอร์ตี | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `value` | `0` | งานไปถึงไหนแล้ว |
| `total` | `0` | งานไปได้ไกลแค่ไหน `0` หรือน้อยกว่าคืองานที่ไม่มีอะไรอยู่ข้างใน แสดงเป็นเสร็จแล้ว |
| `fraction` | คำนวณ | เสร็จไปเท่าไร ตั้งแต่ 0 ถึง 1 |
| `percent` | คำนวณ | เปอร์เซ็นต์เต็ม ปัดลง: เป็น 100 เมื่อเสร็จสิ้นเท่านั้น |

| พร็อพเพอร์ตีสไตล์ | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `chars` | `dos` | อักขระ: `dos` (`█▒`) หรือ `ascii` (`#.`) |
| ส่วน `::done` | สไตล์ของวิดเจ็ต | ส่วนที่เสร็จแล้ว เพื่อให้สไตล์ชีตกำหนดสีแยกจากส่วนที่เหลือ |

ความสูงเริ่มต้นของมันคือหนึ่งแถว เมื่อไม่มี `tooltip` ของตัวเอง การวางเมาส์พักไว้บนมันจะแสดงว่าเสร็จไปเท่าไรพอดี จากทั้งหมดเท่าไร และเหลืออีกเท่าไร

## ดูเพิ่มเติม

- [`ProgressBar` ในเอกสารอ้างอิงไลบรารี](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- [Spinner](spinner.md) สำหรับงานที่บอกไม่ได้ว่าจะจบเมื่อใด
- [ลูปเหตุการณ์](../02-event-loop.md) สำหรับการรายงานผลจากเธรด
