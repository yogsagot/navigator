<!-- source: ae6b7e0dd26f -->
# ButtonRow

แถวปุ่มของกล่องโต้ตอบเอง: ปุ่มทุกปุ่มกว้างเท่ากัน ห่างกันสองเซลล์ และจัดกึ่งกลาง เป็น [HorizontalLayout](horizontal-layout.md) ที่วางปุ่มซึ่งกล่องโต้ตอบจะต้องวางเองด้วยมือหากไม่มีมัน

![กล่องโต้ตอบที่มีแถวปุ่มของตัวเองสามปุ่ม: Replace, Skip และ Cancel](../../en/widgets/shots/button-row.svg)

## ในมาร์กอัป

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Ask what to do with a file that is already there.
OverwriteDialog(Dialog):
    modal_width: 50
    modal_height: 8
    title: "Copy"
    buttons: "none"
    buttons_row: (replace, skip, abandon)

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "readme.txt is already there."

    ButtonRow:
        anchors:
            left: 0
            right: 0
            bottom: 2
        Button:
            id: replace
            text: "~R~eplace"
            default: True
            on_click: root.close("replace")
        Button:
            id: skip
            text: "~S~kip"
            on_click: root.close("skip")
        Button:
            id: abandon
            text: "Cancel"
            on_click: root.close(None)
```

`buttons: "none"` ตัดปุ่ม OK และ Cancel ของกล่องโต้ตอบเองออก ส่วน `buttons_row` ระบุปุ่มเหล่านี้แทน ปุ่มเหล่านี้จึงมาเป็นลำดับสุดท้ายในลำดับ Tab เช่นเดียวกับปุ่มของกล่องโต้ตอบเอง

## ใน Python

<!-- shot: 56x10 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="none", modal_width=50, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=46, text="readme.txt is already there.")
    row = ButtonRow(parent=dialog, x=0, y=4, width=50)
    Button("~R~eplace", parent=row, default=True)
    Button("~S~kip", parent=row)
    Button("Cancel", parent=row)
    return dialog
```

## พร็อพเพอร์ตี

| พร็อพเพอร์ตี | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `button_width` | `11` | จำนวนเซลล์ที่แต่ละปุ่มได้รับ (เก้าเซลล์สำหรับหน้าปุ่มและเครื่องหมาย หนึ่งเซลล์สำหรับเงา และอีกหนึ่งเซลล์เป็นช่องว่าง) `0` จะกำหนดขนาดแต่ละปุ่มตามป้ายของมัน |
| `spacing` | `2` | จำนวนเซลล์ระหว่างสองปุ่ม |
| `justify` | `"center"` | ตำแหน่งที่แถวตั้งอยู่ ไม่มีสิ่งใดขยายออก ปุ่มจึงอยู่กึ่งกลางเสมอ |

แถวสูงสองแถวเว้นแต่จะระบุเป็นอย่างอื่น `basis` (และ `grow`) ของลูกเองใน `style:` ของมันมีผลเหนือ `button_width` และปุ่มที่ซ่อนอยู่จะสละช่องของมัน เพื่อให้ปุ่มที่เหลืออยู่กึ่งกลาง

## ดูเพิ่มเติม

- [`ButtonRow` ในเอกสารอ้างอิงไลบรารี](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [กล่องโต้ตอบและตัวควบคุม](../09-dialogs-and-controls.md)
