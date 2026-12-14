<!-- source: 36b89890519f -->
# MaskedField

ป้ายและ [MaskedLine](masked-line.md) วางเคียงกัน: ตัวเลขในตำแหน่งที่ตายตัว และไม่มีสิ่งอื่น รูปทรงแบบ [Field](field.md) แต่ไม่มีปุ่มประวัติ

![ช่องแบบมาสก์ในกล่องโต้ตอบที่เก็บเวลา](../../en/widgets/shots/masked-field.svg)

## ในมาร์กอัป

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.masked_field import MaskedField

#: When to start.
StartDialog(Dialog):
    modal_width: 36
    modal_height: 9
    title: "Start"

    MaskedField:
        id: when
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~A~t"
        label_width: 6
        mask: "99:99"
```

## ใน Python

<!-- shot: 42x11 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.masked_field import MaskedField


def example() -> Dialog:
    dialog = Dialog(title="Start", modal_width=36, modal_height=9)
    when = MaskedField(parent=dialog, x=2, y=2, width=13, label_text="~A~t", label_width=6, mask="99:99")
    when.value = "23:59"
    return dialog
```

`value` เข้าถึงบรรทัดข้างใน (`field.entry.value`) ได้ทั้งอ่านและเขียน

## พร็อพเพอร์ตี

| พร็อพเพอร์ตี | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `value` | `""` | ข้อความในบรรทัด (ชื่อแฝงของ `entry.value`) |
| `label_text` | `""` | ป้าย ที่มีช่วง `~A~` หนึ่งช่วง |
| `label_width` | `12` | จำนวนคอลัมน์ที่ป้ายใช้ก่อนบรรทัดจะเริ่ม |
| `mask` | `""` | รูปทรง: `9` คือตำแหน่งของตัวเลข สิ่งอื่นใดคืออักขระตามตัว |
| `base` | `10` | ตำแหน่งหนึ่งรับตัวเลขใดบ้าง ตั้งแต่ `0` ถึง `base - 1` |
| `page_keys` | `True` | PgUp และ PgDn จะเพิ่มลดบรรทัดทีละสิบ หรือส่งต่อออกไปด้านนอก |
| `key` | `""` | สิ่งที่ช่องนี้แก้ไข ตามชื่อ สำหรับหน้าที่กำหนดค่าเริ่มต้นและรวบรวมค่าจากช่องต่าง ๆ ของมัน |

ส่วนต่าง ๆ ของมันมี id: `caption` (`Label`) และ `entry` (`MaskedLine`)

## ปุ่ม

Alt+ตัวอักษร ย้ายแป้นพิมพ์ไปที่บรรทัด ปุ่มอื่นทุกปุ่มเป็นของ [MaskedLine](masked-line.md)

## ดูเพิ่มเติม

- [`MaskedField` ในเอกสารอ้างอิงไลบรารี](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [กล่องโต้ตอบและตัวควบคุม](../09-dialogs-and-controls.md)
