<!-- source: 2238d4e7a151 -->
# TimeField

ป้าย บรรทัดที่เก็บเวลา และปุ่ม `▐↓▌` ที่เปิดหน้าปัดนาฬิกาลงมาให้เลือกเวลา: [Field](field.md) ที่ปุ่มประวัติของมันเป็น [TimeButton](time-button.md) บรรทัดนั้นเป็น [MaskedLine](masked-line.md) ที่มีตัวเลขอยู่ในตำแหน่งที่ `time_format` กำหนดให้

![ช่องเวลาที่มีค่า 09:30:00 ในกล่องโต้ตอบ](../../en/widgets/shots/time-field.svg)

## ในมาร์กอัป

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.time_field import TimeField

#: Ask when the alarm rings.
AlarmDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Alarm"

    TimeField:
        id: rings
        x: 2
        y: 2
        width: 24
        height: 1
        label_text: "~R~ings at"
        label_width: 10
        time_format: "%H:%M:%S"
```

เช่นเดียวกับ [DateField](date-field.md) `TimeField` ไม่มีความสูงของตัวเอง: ให้เขียน `height: 1` `value` คือข้อความในบรรทัดตามการสะกดของ `time_format` ให้ตั้งค่ามันหลังจากสร้างช่องแล้ว

รูปแบบ 12 ชั่วโมง (`%I:%M %p`) อ่านและเขียนด้วย `am`/`pm` รูปแบบที่ไม่มี `%S` จะละวินาทีออกจากหน้าปัดด้วย

## ใน Python

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.time_field import TimeField


def example() -> Dialog:
    dialog = Dialog(title="Alarm", modal_width=40, modal_height=8)
    rings = TimeField(parent=dialog, x=2, y=2, width=24, height=1, label_text="~R~ings at", label_width=10,
                      time_format="%H:%M:%S")
    rings.value = "09:30:00"    # an alias of the line's value: set once the field is built
    return dialog
```

## พร็อพเพอร์ตี

| พร็อพเพอร์ตี | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `label_text` | `""` | ป้าย พร้อมช่วง `~A~` หนึ่งช่วง |
| `label_width` | `12` | จำนวนคอลัมน์ที่ป้ายใช้ก่อนบรรทัดจะเริ่ม |
| `time_format` | `"%H:%M:%S"` | วิธีที่บรรทัดสะกดเวลา ด้วยไดเรกทีฟของ `strftime` |
| `value` | `""` | ข้อความในบรรทัด (ชื่อแฝงของ `value` ของ `MaskedLine` ของมัน) |

ลูกของมันมี id: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) และ `picker` ([TimeButton](time-button.md))

## ปุ่ม

| ปุ่ม | ทำอะไร |
|---|---|
| ตัวเลข | พิมพ์ทับตำแหน่งที่รูปแบบกำหนดให้ |
| Up, Down | ปรับเวลาทีละหน่วยของตำแหน่งที่อยู่ใต้เครื่องหมายแทรก (caret) โดยวนรอบวัน |
| Alt+Down | เปิดหน้าปัดนาฬิกาลงมา |
| Alt+ตัวอักษร | ตัวอักษรที่ทำเครื่องหมายในป้ายจะให้โฟกัสแก่บรรทัด |

การปรับจะทดค่าแบบนาฬิกา: `23:59:30` บวกหนึ่งนาทีเป็น `00:00:30`

## ดูเพิ่มเติม

- [`TimeField` ในเอกสารอ้างอิงไลบรารี](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [กล่องโต้ตอบและตัวควบคุม](../09-dialogs-and-controls.md)
