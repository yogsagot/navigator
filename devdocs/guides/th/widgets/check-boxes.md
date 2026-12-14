<!-- source: ab11515117ab -->
# CheckBoxes

คอลัมน์ของช่องเปิด/ปิดที่เป็นอิสระต่อกัน ตรงกับ `TCheckBoxes` ของ Turbo Vision ค่า `value` ของมันเป็นตัวเลขตัวเดียว หนึ่งบิตต่อหนึ่งรายการ ดังนั้นช่องสามช่องที่ทำเครื่องหมายช่องแรกและช่องสุดท้ายจะอ่านได้ `0b101` เป็น [Cluster](cluster.md) เช่นเดียวกับ [RadioButtons](radio-buttons.md)

![ช่องทำเครื่องหมายสามช่องในกล่องโต้ตอบ ช่องแรกและช่องสุดท้ายถูกทำเครื่องหมาย ช่องกลางอยู่ในสถานะผสม](../../en/widgets/shots/check-boxes.svg)

## ในมาร์กอัป

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: How to copy.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Copy"

    CheckBoxes:
        id: options
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"]
        tooltips: ["Keep the files' modes and owners", "", "Read each file back after writing it"]
```

กำหนดเครื่องหมายเริ่มต้นจาก Python เป็นตัวเลข: `dialog.options.value = 0b101`

## ใน Python

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=40, modal_height=10)
    CheckBoxes(parent=dialog, x=2, y=2, width=36, height=3,
               items=["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"],
               value=0b101, mixed=0b010)
    return dialog
```

อ่านค่ากลับได้ทั้งทีละบิตและตามป้าย (caption):

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` แสดงช่องเป็น `[?]` คือไม่เปิดและไม่ปิด ใช้กับกล่องโต้ตอบเดียวที่ครอบคลุมหลายสิ่งซึ่งมีค่าไม่ตรงกัน บิตเช่นนั้นจะเป็นปิดใน `value` การกดหนึ่งครั้งจะเปลี่ยนเป็นเปิด และบิตที่อยู่ใน `tristate` สามารถกลับมาเป็น `[?]` ได้อีก

## พร็อพเพอร์ตี

| พร็อพเพอร์ตี | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `items` | `[]` | ป้ายของแต่ละรายการ แต่ละป้ายมีตัวอักษร `~A~` ได้ตามต้องการ |
| `value` | `0` | ช่องที่ถูกทำเครื่องหมาย บิต *i* สำหรับรายการ *i* |
| `mixed` | `0` | ช่องที่แสดงเป็น `[?]` |
| `tristate` | `0` | ช่องที่การกดสามารถพากลับมาเป็น `[?]` ได้ |
| `sel` | `0` | รายการที่แป้นพิมพ์อยู่ การย้ายมันไม่ทำเครื่องหมายสิ่งใด |
| `enable_mask` | `-1` | รายการที่เปลี่ยนค่าได้ หนึ่งบิตต่อรายการ บิตที่ล้างแล้วทำให้รายการเป็นสีเทา |
| `tooltips` | `[]` | คำแนะนำเครื่องมือ (tooltip) ของแต่ละรายการ เรียงตรงกับ `items` |
| `checked` | | ป้ายที่ถูกทำเครื่องหมาย โดยไม่มีเครื่องหมาย `~` (อ่านอย่างเดียว) |

แถวที่มากกว่าที่ `height` จุได้จะต่อในคอลัมน์ถัดไป เครื่องหมายจะเป็นไปตาม `--marks` ของแอปพลิเคชัน (`[X]`, `[■]`...) หรือตามพร็อพเพอร์ตีสไตล์ `look`

## ปุ่ม

| ปุ่ม | ทำอะไร |
|---|---|
| Up, Down, Home, End | ย้ายไปมาระหว่างรายการ |
| Left, Right | ไปคอลัมน์ถัดไป เมื่อมีหลายคอลัมน์ |
| Space | ทำเครื่องหมายหรือเอาเครื่องหมายออกจากรายการ |
| Alt+ตัวอักษร, ตัวอักษร | ทำเครื่องหมายหรือเอาเครื่องหมายออกจากรายการที่ป้ายกำหนดตัวอักษรนั้นไว้ |

การคลิกจะทำเครื่องหมายรายการที่อยู่ใต้ตัวชี้เมาส์

## ดูเพิ่มเติม

- [`CheckBoxes` ในเอกสารอ้างอิงไลบรารี](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [กล่องโต้ตอบและตัวควบคุม](../09-dialogs-and-controls.md)
