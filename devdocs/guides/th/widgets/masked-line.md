<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

บรรทัดที่ตัวเลขมีตำแหน่งตายตัว: วันที่ เวลา โหมดของไฟล์ ตัวคั่นเป็นส่วนหนึ่งของบรรทัดและพิมพ์ทับไม่ได้ ใส่ได้เฉพาะตัวเลข ในตำแหน่งที่มีไว้สำหรับตัวเลข ข้างใต้เป็น [InputLine](input-line.md) จึงวางได้ทุกที่ที่ InputLine วางได้

![บรรทัดแบบมีมาสก์สองบรรทัดในกล่องโต้ตอบ: วันที่และโหมดไฟล์เลขฐานแปด](../../en/widgets/shots/masked-line.svg)

## ในมาร์กอัป

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine

#: Set a file's date and mode.
StampDialog(Dialog):
    modal_width: 36
    modal_height: 11
    title: "Stamp"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~D~ate"
        link: date

    MaskedLine:
        id: date
        x: 11
        y: 2
        width: 12
        mask: "99-99-9999"

    Label:
        x: 2
        y: 4
        width: 8
        text: "~M~ode"
        link: mode

    MaskedLine:
        id: mode
        x: 11
        y: 4
        width: 6
        mask: "9999"
        base: 8
```

`mask` คือรูปแบบ: `9` คือตำแหน่งสำหรับตัวเลข `A` คือตำแหน่งสำหรับ `a` หรือ `p` ของ `am`/`pm` ในเวลาแบบ 12 ชั่วโมง และสิ่งอื่นใดจะถูกวาดตามที่เป็นและถูกข้ามไป `mask_for("%d-%m-%Y")` (ในโมดูลเดียวกัน) สร้างมาสก์จากรูปแบบของ `strftime`

## ใน Python

<!-- shot: 42x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine


def example() -> Dialog:
    dialog = Dialog(title="Stamp", modal_width=36, modal_height=11)
    date = MaskedLine(parent=dialog, x=11, y=2, width=12, mask="99-99-9999", value="31-12-1999")
    mode = MaskedLine(parent=dialog, x=11, y=4, width=6, mask="9999", base=8, value="0644")
    Label(parent=dialog, x=2, y=2, width=8, text="~D~ate", link=date)
    Label(parent=dialog, x=2, y=4, width=8, text="~M~ode", link=mode)
    return dialog
```

`value` คือข้อความทั้งหมด รวมทั้งตัวคั่น บรรทัดที่ว่างจะว่างอยู่จนกว่าจะมีตัวเลขใส่เข้ามา หลังจากนั้นตำแหน่งที่ว่างจะเป็นช่องว่าง ดังนั้นตรวจสอบ `value` ก่อนอ่านเป็นวันที่

## พร็อพเพอร์ตี

| พร็อพเพอร์ตี | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `mask` | `""` | รูปแบบ: `9` ตำแหน่งของตัวเลข `A` ตำแหน่งของ `am`/`pm` สิ่งอื่นเป็นตัวอักษรตามตัว |
| `base` | `10` | ตัวเลขที่ตำแหน่งหนึ่งรับได้ คือ `0` ถึง `base - 1` เป็นแปดสำหรับโหมดไฟล์ |
| `page_keys` | `True` | PgUp และ PgDn เพิ่มลดตำแหน่งทีละสิบหรือไม่ ถ้าปิด ปุ่มทั้งสองจะส่งต่อออกไปด้านนอก |
| `value` | `""` | ข้อความ เหมือนของ [InputLine](input-line.md) |

## ปุ่ม

| ปุ่ม | ทำอะไร |
|---|---|
| ตัวเลข | เขียนทับตำแหน่งใต้เครื่องหมายแทรก (caret) แล้วเครื่องหมายแทรกไปยังตำแหน่งถัดไป |
| `a`, `p` | กำหนดตำแหน่ง `am`/`pm` ไม่ว่าเครื่องหมายแทรกจะอยู่ที่ใด |
| Left, Right, Home, End | ย้ายไปมาระหว่างตำแหน่ง |
| Up, Down | เพิ่มลดตัวเลขใต้เครื่องหมายแทรกตามค่าของตำแหน่งนั้น โดยทดและวนรอบ |
| PgUp, PgDn | เพิ่มลดทีละสิบเท่าของค่านั้น |
| Delete, Backspace | ล้างตำแหน่งใต้เครื่องหมายแทรก จากนั้น Backspace ถอยกลับหนึ่งตำแหน่ง |
| Alt+Down | เปิดตัวเลือกค่า (picker) ของปุ่มลงมา ใน [DateField](date-field.md) หรือ [TimeField](time-field.md) |

ปุ่มอื่นทั้งหมดถูกปฏิเสธ รวมทั้งตัวอักษรและการวาง ยกเว้นปุ่มของกล่องโต้ตอบเอง

## ดูเพิ่มเติม

- [`MaskedLine` ในเอกสารอ้างอิงไลบรารี](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [กล่องโต้ตอบและตัวควบคุม](../09-dialogs-and-controls.md)
