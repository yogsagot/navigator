<!-- source: 42c4982f6bf9 -->
# Field

ป้ายและบรรทัดที่ป้ายนั้นระบุชื่อ วางเคียงกัน พร้อมปุ่ม `▐↓▌` (ไม่บังคับ) ที่เปิดบรรทัดที่เคยพิมพ์ไว้ก่อนลงมา: [Label](label.md), [InputLine](input-line.md) และปุ่ม [History](history-list.md) เรียงเป็นแถว เป็นวิธีที่กล่องโต้ตอบส่วนใหญ่ใช้ขอข้อความหนึ่งบรรทัด

![ช่องสองช่องในกล่องโต้ตอบ ช่องแรกมีปุ่มประวัติ](../../en/widgets/shots/field.svg)

## ในมาร์กอัป

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Connect to a server.
ConnectDialog(Dialog):
    modal_width: 50
    modal_height: 11
    title: "Connect"

    Field:
        id: host
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~H~ost"
        label_width: 8
        history_id: "connect_host"

    Field:
        id: user
        y: 4
        anchors:
            left: 2
            right: 2
        label_text: "~U~ser"
        label_width: 8
```

ช่องสูงหนึ่งแถว ไม่ต้องเขียน `height: 1` บรรทัดที่พิมพ์ลงในช่องที่มี `history_id` เดียวกันจะถูกเสนอโดยทุกช่องเหล่านั้น OK บันทึกบรรทัดไว้ แต่ Cancel ไม่บันทึก

## ใน Python

<!-- shot: 56x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Connect", modal_width=50, modal_height=11)
    host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8,
                 history_id="connect_host")
    host.value = "example.org"
    user = Field(parent=dialog, x=2, y=4, width=46, label_text="~U~ser", label_width=8)
    user.choices = ["root", "juris"]          # a fixed list instead of a history
    return dialog
```

`value` เข้าถึงบรรทัดข้างใน (`field.entry.value`) ได้ทั้งอ่านและเขียน ให้อ่านมันจาก `accept()`

## พร็อพเพอร์ตี

| พร็อพเพอร์ตี | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `value` | `""` | ข้อความในบรรทัด (ชื่อแฝงของ `entry.value`) |
| `label_text` | `""` | ป้าย ที่มีช่วง `~A~` หนึ่งช่วง |
| `label_width` | `12` | จำนวนคอลัมน์ที่ป้ายใช้ก่อนบรรทัดจะเริ่ม |
| `history_id` | `""` | ประวัติที่บรรทัดจดจำลงไป การระบุชื่อจะแสดงปุ่ม `▐↓▌` ซึ่งใช้สามคอลัมน์ |
| `choices` | `[]` | รายการตายตัวที่ปุ่มเปิดลงมาแทนประวัติ |
| `key` | `""` | สิ่งที่ช่องนี้แก้ไข ตามชื่อ สำหรับหน้าที่กำหนดค่าเริ่มต้นและรวบรวมค่าจากช่องต่าง ๆ ของมัน |

ส่วนต่าง ๆ ของมันมี id: `caption` (`Label`), `entry` (`InputLine`) และ `history` (ปุ่ม)

## ปุ่ม

| ปุ่ม | ทำอะไร |
|---|---|
| Alt+ตัวอักษร | ย้ายแป้นพิมพ์ไปที่บรรทัด โดยตัวอักษรคือตัวที่ป้ายทำเครื่องหมายไว้ |
| Down | เปิดประวัติหรือตัวเลือกลงมา |

ปุ่มอื่นทุกปุ่มเป็นของ [InputLine](input-line.md)

## ดูเพิ่มเติม

- [`Field` ในเอกสารอ้างอิงไลบรารี](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [กล่องโต้ตอบและตัวควบคุม](../09-dialogs-and-controls.md)
