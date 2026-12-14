<!-- source: 5f9aca1879be -->
# TimeButton

ปุ่ม `▐↓▌` ข้างบรรทัดเวลา และ `TimePicker` ที่มันเปิดลงมา: หน้าปัดนาฬิกาเล็ก ๆ ที่มีชั่วโมง นาที และวินาทีวางเคียงกัน โดยมีลูกศรอยู่เหนือและใต้แต่ละช่อง ปุ่มอ่านบรรทัดของมันตาม `time_format` เปิดที่เวลานั้น (หรือเวลาปัจจุบัน) และเขียนเวลาที่เลือกกลับลงไปในรูปแบบการสะกดเดียวกัน [TimeField](time-field.md) คือป้าย (caption) บรรทัด และปุ่มนี้รวมกันเป็นชิ้นเดียว

![บรรทัดเวลาที่เปิดตัวเลือกค่า (picker)ลงมา ที่ 09:30:00](../../en/widgets/shots/time-button.svg)

## ในมาร์กอัป

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for
from navml.widgets.dialog.time_button import TimeButton

#: A time line and its picker, laid out by hand.
MeetingDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Meeting"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~B~egins at"
        link: hour

    MaskedLine:
        id: hour
        x: 13
        y: 2
        width: 10
        mask: mask_for("%H:%M:%S")

    TimeButton:
        id: picker
        x: 23
        y: 2
        width: 3
        height: 1
        link: hour
        time_format: "%H:%M:%S"
```

`link` ระบุบรรทัดที่ปุ่มอ่านและเติมค่า Alt+Down ในบรรทัดจะเปิดตัวเลือกค่าลงมา เหมือนการคลิกที่ปุ่ม

## ใน Python

<!-- shot: 44x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for
from navml.widgets.dialog.time_button import TimeButton


def example() -> Dialog:
    dialog = Dialog(title="Meeting", modal_width=40, modal_height=8)
    hour = MaskedLine(parent=dialog, x=13, y=2, width=10, mask=mask_for("%H:%M:%S"), value="09:30:00")
    Label(parent=dialog, x=2, y=2, width=10, text="~B~egins at", link=hour)
    TimeButton(parent=dialog, x=23, y=2, width=3, height=1, link=hour, time_format="%H:%M:%S")
    return dialog
```

`button.open()` เปิดตัวเลือกค่าลงมาจากโค้ด โดยคืน `TimePicker` หรือ `None` เมื่อบรรทัดรับเวลาไม่ได้

## TimePicker

| พร็อพเพอร์ตีของ `TimePicker` | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `values` | `(0, 0, 0)` | ชั่วโมง นาที และวินาที ในแบบ 24 ชั่วโมงเสมอ |
| `column` | `0` | ช่องที่ปุ่มกดเพิ่มลด: 0, 1 หรือ 2 |
| `seconds` | `True` | แสดงและเพิ่มลดวินาทีหรือไม่ |
| `twelve` | `False` | แสดงชั่วโมงเป็น 1 ถึง 12 หรือไม่ โดยมีคอลัมน์ `am`/`pm` อยู่ท้ายสุด |

ปุ่มกำหนด `seconds` และ `twelve` จากรูปแบบของมัน: `%S` แสดงวินาที `%p` แสดงคอลัมน์ `am`/`pm`

## พร็อพเพอร์ตี

| พร็อพเพอร์ตี | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `link` | `None` | บรรทัดที่ปุ่มอ่านและเติมค่า |
| `time_format` | `"%H:%M:%S"` | วิธีที่บรรทัดสะกดเวลา ตามไดเรกทีฟของ `strftime` |

## ปุ่ม

ในบรรทัด:

| ปุ่ม | ทำอะไร |
|---|---|
| Alt+Down | เปิดตัวเลือกค่าลงมา |
| Up, Down | เพิ่มหรือลดเวลาทีละหน่วยตามตำแหน่งใต้เครื่องหมายแทรก (caret) |

ในตัวเลือกค่า:

| ปุ่ม | ทำอะไร |
|---|---|
| Left, Right, Tab, Shift+Tab | เลือกชั่วโมง นาที หรือวินาที |
| Up, Down | เพิ่มหรือลดช่องที่เลือกทีละหนึ่ง โดยวนกลับ |
| PgUp, PgDn | เพิ่มหรือลดทีละสิบ |
| ตัวเลขสองหลัก | กำหนดค่า แล้วไปยังช่องถัดไป |
| N | เวลาปัจจุบัน |
| A, P | ก่อนเที่ยงหรือหลังเที่ยง บนหน้าปัดแบบ 12 ชั่วโมง |
| Enter | เลือก: เวลาจะถูกใส่ลงในบรรทัด |
| Esc | ปิด โดยปล่อยบรรทัดไว้อย่างเดิม |

การคลิกที่ตัวเลขจะเลือกช่องนั้น การคลิกที่ `▲` หรือ `▼` จะเพิ่มหรือลดค่า และการหมุนล้อเมาส์เหนือตัวเลขจะเพิ่มหรือลดตัวเลขนั้น

## ดูเพิ่มเติม

- [`TimeButton` ในเอกสารอ้างอิงไลบรารี](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [กล่องโต้ตอบและตัวควบคุม](../09-dialogs-and-controls.md)
