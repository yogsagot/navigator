<!-- source: 9a294b3f4fbf -->
# DateField

ป้าย บรรทัดที่เก็บวันที่ และปุ่ม `▐↓▌` ที่เปิดปฏิทินลงมาให้เลือกวันที่: เป็น [Field](field.md) ที่ปุ่มประวัติเป็น [DateButton](date-button.md) บรรทัดนั้นเป็น [MaskedLine](masked-line.md) ที่มีตัวเลขอยู่ในตำแหน่งที่ `date_format` กำหนด

![ช่องวันที่ที่เก็บ 15-03-2026 ในกล่องโต้ตอบ](../../en/widgets/shots/date-field.svg)

## ในมาร์กอัป

```nml
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog

#: Ask when a task is due.
DueDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Due date"

    DateField:
        id: due
        x: 2
        y: 2
        width: 26
        height: 1
        label_text: "~D~ue on"
        label_width: 10
        date_format: "%d-%m-%Y"
```

ต่างจาก [Field](field.md) ตรงที่ `DateField` ไม่มีความสูงของตัวเอง: ให้เขียน `height: 1` ไว้ `value` คือข้อความของบรรทัด ในรูปแบบที่ `date_format` สะกด กำหนดค่าเริ่มต้นจาก Python (`dialog.due.value = "15-03-2026"`) และอ่านกลับด้วยวิธีเดียวกัน `datetime.datetime.strptime(value, format)` จะแปลงค่านั้นเป็นวันที่

## ใน Python

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Due date", modal_width=40, modal_height=8)
    due = DateField(parent=dialog, x=2, y=2, width=26, height=1, label_text="~D~ue on", label_width=10,
                    date_format="%d-%m-%Y")
    due.value = "15-03-2026"    # an alias of the line's value: set once the field is built
    return dialog
```

## พร็อพเพอร์ตี

| พร็อพเพอร์ตี | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `label_text` | `""` | ป้าย ที่มีช่วง `~A~` หนึ่งช่วง |
| `label_width` | `12` | จำนวนคอลัมน์ที่ป้ายใช้ก่อนบรรทัดจะเริ่ม |
| `date_format` | `"%d-%m-%Y"` | วิธีที่บรรทัดสะกดวันที่ ด้วยไดเรกทีฟของ `strftime` |
| `value` | `""` | ข้อความในบรรทัด (ชื่อแฝงของ `value` ของ `MaskedLine` ของมัน) |

ลูกของมันมี id: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) และ `picker` ([DateButton](date-button.md))

## ปุ่ม

| ปุ่ม | ทำอะไร |
|---|---|
| ตัวเลข | พิมพ์ทับตำแหน่งที่รูปแบบกำหนดให้ |
| Up, Down | เพิ่มหรือลดวันที่ตามตำแหน่งที่อยู่ใต้เครื่องหมายแทรก: หนึ่งหรือสิบวัน หนึ่งหรือสิบเดือน ปีจนถึงหลักพัน |
| Alt+Down | เปิดปฏิทินลงมา |
| Alt+ตัวอักษร | ตัวอักษรที่ทำเครื่องหมายไว้ในป้ายย้ายโฟกัสไปที่บรรทัด |

การเพิ่มลดจะทดค่าแบบที่ปฏิทินทำ: `31-10-2026` บวกหนึ่งวันเป็น `01-11-2026`

## ดูเพิ่มเติม

- [`DateField` ในเอกสารอ้างอิงไลบรารี](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [กล่องโต้ตอบและตัวควบคุม](../09-dialogs-and-controls.md)
