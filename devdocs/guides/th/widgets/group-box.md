<!-- source: 9e5d10a7bc22 -->
# GroupBox

กรอบเส้นเดี่ยวที่มีชื่อ ล้อมรอบตัวควบคุมที่เกี่ยวข้องกัน แบบที่หน้าต่างข้อมูลระบบของ DOS Navigator วาดกล่องของมัน: มุมมองแบบมีกรอบของ Turbo Vision ที่มีป้ายอยู่บนเส้นบนสุด มันไม่รับแป้นพิมพ์เลย ตัวควบคุมที่อยู่ข้างในเป็นผู้รับ

![กล่องกลุ่มชื่อ Options ล้อมรอบช่องทำเครื่องหมายสองช่อง](../../en/widgets/shots/group-box.svg)

## ในมาร์กอัป

ลูกถูกวางในพิกัดของกล่องเอง กรอบใช้แถวและคอลัมน์ด้านนอกสุดของแต่ละด้าน ดังนั้นช่องว่างช่องแรกคือ `x: 1`, `y: 1`

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.group_box import GroupBox

#: Choose how to search.
SearchDialog(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Search"

    GroupBox:
        x: 2
        y: 2
        height: 4
        anchors:
            right: 2
        title: "~O~ptions"

        CheckBoxes:
            id: options
            x: 1
            y: 1
            height: 2
            anchors:
                right: 1
            items: ["~C~ase sensitive", "~W~hole words"]
```

## ใน Python

<!-- shot: 44x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.group_box import GroupBox


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=40, modal_height=10)
    box = GroupBox(parent=dialog, x=2, y=2, width=36, height=4, title="~O~ptions")
    CheckBoxes(parent=box, x=1, y=1, width=34, height=2, items=["~C~ase sensitive", "~W~hole words"])
    return dialog
```

## พร็อพเพอร์ตี

| พร็อพเพอร์ตี | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `title` | `""` | ป้ายบนขอบด้านบน ห่างเข้ามาสองช่อง มีช่องว่างทั้งสองข้าง ส่วน `~A~` วาดด้วยสีของปุ่มลัด ถ้าว่าง: ไม่มีป้าย |

| พร็อพเพอร์ตีสไตล์ | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `border` | `single` | อักขระของกรอบ: หนึ่งในชุดอักขระกรอบ (`single`, `double`...) |

ส่วน (part) ของมันคือ `title` และ `shortcut` เพื่อให้สไตล์ชีตกำหนดสีของป้ายและตัวอักษรที่ทำเครื่องหมายไว้

## ดูเพิ่มเติม

- [`GroupBox` ในเอกสารอ้างอิงไลบรารี](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [สไตล์ชีต](../06-stylesheets.md)
