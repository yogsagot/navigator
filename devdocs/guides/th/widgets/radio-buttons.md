<!-- source: 6d035ea79436 -->
# RadioButtons

คอลัมน์ของตัวเลือกซึ่งเลือกได้เพียงหนึ่งเดียวพอดี: `TRadioButtons` ของ Turbo Vision `value` ของมันคือดัชนีของตัวเลือกที่ถูกเลือก เป็น [Cluster](cluster.md) เช่นเดียวกับ [CheckBoxes](check-boxes.md)

![ปุ่มตัวเลือกสามปุ่มในกล่องโต้ตอบ ปุ่มที่สองถูกเลือก](../../en/widgets/shots/radio-buttons.svg)

## ในมาร์กอัป

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

#: How to sort.
SortDialog(Dialog):
    modal_width: 36
    modal_height: 10
    title: "Sort"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~S~ort by"
        link: order

    RadioButtons:
        id: order
        x: 13
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["~N~ame", "Si~z~e", "~D~ate"]
```

## ใน Python

<!-- shot: 42x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons


def example() -> Dialog:
    dialog = Dialog(title="Sort", modal_width=36, modal_height=10)
    order = RadioButtons(parent=dialog, x=13, y=2, width=21, height=3,
                         items=["~N~ame", "Si~z~e", "~D~ate"], value=1)
    Label(parent=dialog, x=2, y=2, width=10, text="~S~ort by", link=order)
    return dialog
```

อ่านคำตอบเป็นดัชนีหรือเป็นป้ายของมัน:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## พร็อพเพอร์ตี

| พร็อพเพอร์ตี | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `items` | `[]` | ป้ายต่าง ๆ แต่ละป้ายอาจมีตัวอักษร `~A~` |
| `value` | `0` | ดัชนีของไอเท็มที่ถูกเลือก |
| `sel` | `0` | ไอเท็มที่คีย์บอร์ดอยู่ ที่นี่การเลื่อนมันจะเลือกไอเท็มนั้นด้วย |
| `enable_mask` | `-1` | ไอเท็มที่เลือกได้ บิตละหนึ่งไอเท็ม บิตที่ถูกล้างทำให้ไอเท็มเป็นสีเทา |
| `tooltips` | `[]` | คำแนะนำเครื่องมือ (tooltip) ของแต่ละไอเท็ม ตามลำดับเดียวกับ `items` |
| `choice` | | ป้ายที่ถูกเลือก โดยไม่มีเครื่องหมาย `~` (อ่านอย่างเดียว) |

แถวที่มากกว่าที่ `height` รองรับจะต่อไปในคอลัมน์ถัดไป

## ปุ่ม

| ปุ่ม | ทำอะไร |
|---|---|
| Up, Down, Home, End | เลื่อน และเลือกไอเท็มที่เลื่อนไปถึง |
| Left, Right | คอลัมน์ถัดไป เมื่อมีหลายคอลัมน์ |
| Space | เลือกไอเท็ม |
| Alt+ตัวอักษร, ตัวอักษร | เลือกไอเท็มที่ป้ายของมันทำเครื่องหมายตัวอักษรนั้น |

การคลิกเลือกไอเท็มที่อยู่ใต้ตัวชี้เมาส์

## ดูเพิ่มเติม

- [`RadioButtons` ในเอกสารอ้างอิงไลบรารี](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [กล่องโต้ตอบและตัวควบคุม](../09-dialogs-and-controls.md)
