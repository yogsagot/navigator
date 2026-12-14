<!-- source: 5cc31465d886 -->
# ChoiceField

ป้าย (caption), [ChoiceLine](choice-line.md) และปุ่ม `▐↓▌` ที่เปิดรายการตัวเลือกลงมา รวมอยู่ในแถวเดียว: [Field](field.md) ที่ค่าของมันเป็นได้เพียงหนึ่งในรายการตายตัว เขียนด้วยมาร์กอัปล้วน เป็น `HorizontalLayout` ที่มีสามชิ้น

![ฟิลด์ตัวเลือกสองฟิลด์ในกล่องโต้ตอบ เจ้าของ "root" และกลุ่ม "staff"](../../en/widgets/shots/choice-field.svg)

## ในมาร์กอัป

```nml
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog

#: Give a file to another user and group.
OwnerDialog(Dialog):
    modal_width: 44
    modal_height: 10
    title: "Owner"

    ChoiceField:
        id: owner
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~O~wner"
        label_width: 8
        choices: ["root", "daemon", "www-data", "nobody"]

    ChoiceField:
        id: group
        y: 4
        anchors:
            left: 2
            right: 2
        label_text: "~G~roup"
        label_width: 8
        choices: ["root", "staff", "users"]
```

## ใน Python

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=44, modal_height=10)
    owner = ChoiceField(parent=dialog, x=2, y=2, width=40, label_text="~O~wner", label_width=8)
    owner.choices = ["root", "daemon", "www-data", "nobody"]
    owner.value = "root"
    group = ChoiceField(parent=dialog, x=2, y=4, width=40, label_text="~G~roup", label_width=8)
    group.choices = ["root", "staff", "users"]
    group.value = "staff"
    return dialog
```

`value` และ `choices` เป็นชื่อแฝง (alias) ของพร็อพเพอร์ตีของบรรทัดและของปุ่ม ผู้เรียกจึงไม่ต้องเข้าไปข้างใน: `dialog.owner.value` ชื่อแฝงจะไปถึงเป้าหมายได้ก็ต่อเมื่อฟิลด์สร้างลูกของมันแล้ว ดังนั้นให้กำหนดค่าเหล่านี้หลังจากสร้างฟิลด์ ไม่ใช่เป็นคีย์เวิร์ดอาร์กิวเมนต์ของคอนสตรักเตอร์

## พร็อพเพอร์ตี

| พร็อพเพอร์ตี | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `label_text` | `""` | ป้าย โดยมีตัวอักษร `~A~` หนึ่งตัวที่ย้ายโฟกัสไปยังบรรทัด |
| `label_width` | `12` | จำนวนคอลัมน์ที่ป้ายใช้ก่อนถึงบรรทัด |
| `value` | `""` | ข้อความในบรรทัด: หนึ่งใน `choices` หรือค่าที่ใส่ไว้ตั้งต้น |
| `choices` | `[]` | สิ่งที่ปุ่มเปิดลงมาเป็นรายการ |
| `key` | `""` | สิ่งที่ฟิลด์แก้ไข ตามชื่อ สำหรับหน้าที่ใส่ค่าตั้งต้นและเก็บค่าจากฟิลด์ของตน |

ฟิลด์นี้สูงหนึ่งแถว อย่าเขียน `height: 1` ไว้ใต้มัน ลูกของมันคือ `caption`, `entry` และ `history`

## ปุ่ม

เหมือนของ [ChoiceLine](choice-line.md): ทุกปุ่มยกเว้น Tab, Shift+Tab, Esc, Up, Down และ Alt+ตัวอักษร จะเปิดรายการลงมา โดยปุ่มที่พิมพ์เป็นอักขระได้จะค้นหาในรายการ Alt กับตัวอักษรของป้ายจะย้ายคีย์บอร์ดไปที่บรรทัด

## ดูเพิ่มเติม

- [`ChoiceField` ในเอกสารอ้างอิงไลบรารี](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [กล่องโต้ตอบและตัวควบคุม](../09-dialogs-and-controls.md)
