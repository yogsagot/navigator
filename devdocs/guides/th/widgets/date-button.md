<!-- source: 2d50aa797923 -->
# DateButton

ปุ่ม `▐↓▌` ข้างบรรทัดวันที่ และ `Calendar` ที่มันเปิดลงมา: `TCalendarView` ของ Turbo Vision ที่มีเคอร์เซอร์สำหรับเลือก ปุ่มอ่านบรรทัดของมันตาม `date_format` เปิดที่วันนั้น (หรือวันนี้) และเขียนวันที่เลือกกลับลงไปในรูปแบบการสะกดเดียวกัน [DateField](date-field.md) คือป้าย (caption) บรรทัด และปุ่มนี้รวมกันเป็นชิ้นเดียว

![บรรทัดวันที่ที่เปิดปฏิทินลงมา ที่เดือนมีนาคม 2026](../../en/widgets/shots/date-button.svg)

## ในมาร์กอัป

```nml
from navml.widgets.dialog.date_button import DateButton
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for

#: A date line and its calendar, laid out by hand.
StartDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Start"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~S~tarts on"
        link: day

    MaskedLine:
        id: day
        x: 13
        y: 2
        width: 12
        mask: mask_for("%d-%m-%Y")

    DateButton:
        id: picker
        x: 25
        y: 2
        width: 3
        height: 1
        link: day
        date_format: "%d-%m-%Y"
```

`link` ระบุบรรทัดที่ปุ่มอ่านและเติมค่า Alt+Down ในบรรทัดจะเปิดปฏิทินลงมา เหมือนการคลิกที่ปุ่ม

## ใน Python

<!-- shot: 44x22 -->
```python
from navml.widgets.dialog.date_button import DateButton
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for


def example() -> Dialog:
    dialog = Dialog(title="Start", modal_width=40, modal_height=8)
    day = MaskedLine(parent=dialog, x=13, y=2, width=12, mask=mask_for("%d-%m-%Y"), value="15-03-2026")
    Label(parent=dialog, x=2, y=2, width=10, text="~S~tarts on", link=day)
    DateButton(parent=dialog, x=25, y=2, width=3, height=1, link=day, date_format="%d-%m-%Y")
    return dialog
```

`button.open()` เปิดปฏิทินลงมาจากโค้ด โดยคืน `Calendar` หรือ `None` เมื่อบรรทัดรับวันที่ไม่ได้

## Calendar

ปฏิทินแสดงหนึ่งเดือน: เดือนและปีอยู่ระหว่างลูกศรสองตัวในแถวบนสุด ชื่อวันในสัปดาห์ หกสัปดาห์ และใต้สิ่งเหล่านั้นคือวันที่อยู่ใต้เคอร์เซอร์ซึ่งสะกดตาม `date_format` -- สิ่งที่การเลือกจะเขียนลงไป สัปดาห์เริ่มที่วันจันทร์ (`first_weekday` หรือ `CalendarView.default_first_weekday` สำหรับทุกปฏิทิน) การคลิกที่เดือนหรือปีจะเปิดรายการของเดือนหรือปีลงมา `CalendarView` คือตารางเดียวกันโดยไม่มีกรอบ สำหรับหน้าต่างของตัวเอง

| พร็อพเพอร์ตีของ `CalendarView` | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `day` | `2000-01-01` | วันที่อยู่ใต้เคอร์เซอร์ เดือนที่แสดงคือเดือนของวันนั้น |
| `first_weekday` | `0` | วันในสัปดาห์ของคอลัมน์แรก: 0 คือวันจันทร์ 6 คือวันอาทิตย์ |
| `date_format` | `""` | วิธีที่แถวใต้สัปดาห์สะกดวันที่ ถ้าว่างจะไม่มีแถวนั้น |
| `system` | `"gregorian"` | ระบบปฏิทินของตาราง เป็นคีย์ของ `navml.calendars.SYSTEMS` |
| `label` | `""` | ระบบปฏิทินที่แถวใต้สัปดาห์ใช้สะกดวันที่ |
| `compact` | `False` | แสดงเฉพาะสัปดาห์ที่เดือนนั้นมี โดยแถวที่สะกดวันที่อยู่ใต้สัปดาห์เหล่านั้นทันที |

## พร็อพเพอร์ตี

| พร็อพเพอร์ตี | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `link` | `None` | บรรทัดที่ปุ่มอ่านและเติมค่า |
| `date_format` | `"%d-%m-%Y"` | วิธีที่บรรทัดสะกดวันที่ ตามไดเรกทีฟของ `strftime` |

## ปุ่ม

ในบรรทัด:

| ปุ่ม | ทำอะไร |
|---|---|
| Alt+Down | เปิดปฏิทินลงมา |
| Up, Down | เพิ่มหรือลดวันที่ทีละหน่วยตามตำแหน่งใต้เครื่องหมายแทรก (caret) |

ในปฏิทิน:

| ปุ่ม | ทำอะไร |
|---|---|
| Left, Right, Up, Down | หนึ่งวัน หนึ่งสัปดาห์ |
| PgUp, PgDn | หนึ่งเดือน |
| Ctrl+PgUp, Ctrl+PgDn | หนึ่งปี |
| Home, End | วันแรกและวันสุดท้ายของเดือน |
| T | วันนี้ |
| M, Y | เปิดรายการเดือนหรือปีลงมา |
| Tab, Shift+Tab | สลับระหว่างวัน เดือน และปี |
| Enter, Space | เลือกวันนั้น: วันที่จะถูกใส่ลงในบรรทัด |
| Esc | ปิด โดยปล่อยบรรทัดไว้อย่างเดิม |

การคลิกที่วันใดจะเลือกวันนั้น การคลิกที่ลูกศรหรือการหมุนล้อเมาส์จะเปลี่ยนเดือน

## ดูเพิ่มเติม

- [`DateButton` ในเอกสารอ้างอิงไลบรารี](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md), [HistoryList](history-list.md)
- [กล่องโต้ตอบและตัวควบคุม](../09-dialogs-and-controls.md)
