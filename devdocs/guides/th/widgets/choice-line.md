<!-- source: ff1567019586 -->
# ChoiceLine

บรรทัดที่ใช้เลือก ไม่ใช่พิมพ์ลงไป: ข้อความของมันมาได้จากรายการตายตัวเท่านั้น ซึ่งปุ่ม `▐↓▌` ข้าง ๆ จะเปิดรายการลงมา มันมีหน้าตาและรับโฟกัสเหมือน [InputLine](input-line.md) จึงไม่มีทางพิมพ์ผิด กล่องโต้ตอบส่วนใหญ่ใช้มันผ่าน [ChoiceField](choice-field.md) ซึ่งเพิ่มป้ายและปุ่มให้

![บรรทัดตัวเลือกที่มีค่า "root" พร้อมปุ่มเปิดรายการลงมา](../../en/widgets/shots/choice-line.svg)

## ในมาร์กอัป

รายการเป็นของปุ่ม คือ `History` ที่ได้รับ `choices` และเชื่อมกับบรรทัดนั้น:

```nml
from navml.widgets.dialog.choice_line import ChoiceLine
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.label import Label

#: Give a file to another user.
OwnerDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Owner"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~O~wner"
        link: owner

    ChoiceLine:
        id: owner
        x: 11
        y: 2
        width: 24

    History:
        x: 35
        y: 2
        width: 3
        height: 1
        link: owner
        choices: ["root", "daemon", "www-data", "nobody"]
```

## ใน Python

<!-- shot: 46x10 -->
```python
from navml.widgets.dialog.choice_line import ChoiceLine
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=40, modal_height=8)
    owner = ChoiceLine(parent=dialog, x=11, y=2, width=24, value="root")
    History(parent=dialog, x=35, y=2, width=3, height=1, link=owner,
            choices=["root", "daemon", "www-data", "nobody"])
    Label(parent=dialog, x=2, y=2, width=8, text="~O~wner", link=owner)
    return dialog
```

`owner.drop()` เปิดรายการลงมาจากโค้ด และ `owner.value` คือตัวเลือกที่เลือก

## พร็อพเพอร์ตี

`ChoiceLine` ไม่ได้เพิ่มพร็อพเพอร์ตีใดให้กับของ [InputLine](input-line.md): `value` คือข้อความ ซึ่งเป็นหนึ่งใน `choices` ของปุ่ม หรือค่าที่กำหนดไว้ตั้งแต่แรก รายการคือ `choices` ของ `History` ที่เชื่อมไว้

## ปุ่ม

| ปุ่ม | ทำอะไร |
|---|---|
| ปุ่มใดก็ได้นอกจากที่อยู่ด้านล่าง รวมทั้ง Enter | เปิดรายการลงมา ปุ่มที่พิมพ์เป็นตัวอักษรได้จะเริ่มการค้นหาในรายการด้วย ดังนั้น `ro` จะไปหยุดที่ `root` |
| Tab, Shift+Tab, Esc, Alt+ตัวอักษร | ปล่อยให้กล่องโต้ตอบจัดการ |
| Up, Down | ปล่อยให้กล่องโต้ตอบจัดการ |

การคลิกก็เปิดรายการลงมาเช่นกัน ส่วนการวางจะถูกปฏิเสธ ในรายการที่เปิดลงมา Enter หรือการดับเบิลคลิกจะรับรายการนั้น และ Esc จะคงบรรทัดไว้ตามเดิม

## ดูเพิ่มเติม

- [`ChoiceLine` ในเอกสารอ้างอิงไลบรารี](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [กล่องโต้ตอบและตัวควบคุม](../09-dialogs-and-controls.md)
