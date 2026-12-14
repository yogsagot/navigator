<!-- source: ea6e78e6edaf -->
# DropDown

กล่องที่ปุ่มเปิดลงมาทับบรรทัดหนึ่งของกล่องโต้ตอบ: มีกรอบ มีเงา วางทับกล่องโต้ตอบแบบโมดัล (modal) และปิดลงอีกครั้งด้วย Esc ด้วยการเลือก หรือด้วยการคลิกนอกกล่อง มันไม่ใช่วิดเจ็ตที่คุณวางเอง แต่เป็นฐานที่ดรอปดาวน์ (drop-down) ทั้งสามแบบของไลบรารีใช้ร่วมกัน -- [HistoryList](history-list.md) (รายการ), `Calendar` ของ [DateButton](date-button.md) (เดือน) และ `TimePicker` ของ [TimeButton](time-button.md) (หน้าปัดนาฬิกา) -- และเป็นฐานของดรอปดาวน์ของคุณเองด้วย

![ช่องตัวเลือกที่มีรายการผู้ใช้เปิดลงมาทับกล่องโต้ตอบ](../../en/widgets/shots/drop-down.svg)

## ในมาร์กอัป

ดรอปดาวน์ไม่เคยถูกประกาศ: สิ่งที่ประกาศคือปุ่มที่เปิดมันลงมา ในตัวอย่างนี้ `▐↓▌` ของ [ChoiceField](choice-field.md) เปิด `HistoryList` ของ `choices` ของมันลงมา:

```nml
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog

#: Give a file to another user.
OwnerDialog(Dialog):
    modal_width: 40
    modal_height: 11
    title: "Owner"

    ChoiceField:
        id: owner
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~O~wner"
        label_width: 8
        choices: ["root", "daemon", "www-data", "nobody", "backup"]
```

## ใน Python

<!-- shot: 46x13 -->
```python
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=40, modal_height=11)
    owner = ChoiceField(parent=dialog, x=2, y=2, width=36, label_text="~O~wner", label_width=8)
    owner.choices = ["root", "daemon", "www-data", "nobody", "backup"]
    owner.value = "www-data"
    dialog.owner = owner
    return dialog
```

`dialog.owner.entry.drop()` เปิดรายการลงมาจากโค้ด เช่นเดียวกับที่ปุ่มหรือการคลิกบนบรรทัดทำ

## ดรอปดาวน์ของคุณเอง

ผสม `DropDown` เข้าไปต่อจากวิวที่มันเป็น วางตำแหน่งด้วย `pin_rect` ในพิกัดหน้าจอ แล้วส่งให้ `overlay` ของแอปพลิเคชัน `close()` ปิดมันลง:

```python
from navkit.widget import Widget
from navml.widgets.dialog.drop_down import DropDown
from navml.widgets.dialog.list_viewer import ListViewer


class ColourList(ListViewer, DropDown):
    """The sixteen colour names, dropped under a line; Enter puts one in it."""

    def __init__(self, line: Widget, **kwargs) -> None:
        super().__init__(**kwargs)
        self.line = line

    async def choose(self) -> bool:
        if self.selected is not None:
            self.line.value = self.selected
        self.close()
        return True


def drop_colours(line: Widget) -> None:
    box = ColourList(line, items=["black", "blue", "green", "cyan"])
    x, y = line.offset()
    box.pin_rect(x + line.x - 1, y + line.y + 1, line.width + 2, 6)
    line.application.overlay(box)
```

## พร็อพเพอร์ตี

| พร็อพเพอร์ตี | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `close_on_outside_click` | `True` | การคลิกนอกกล่องจะปิดมันหรือไม่ เช่นเดียวกับ Esc |
| `shadow` | `True` | ทอดเงาแบบหน้าต่าง (แอตทริบิวต์ของคลาส) |

มันเป็นโมดัลตั้งแต่เริ่ม: คีย์บอร์ดอยู่ในมันจนกว่ามันจะปิด

## ปุ่ม

| ปุ่ม | ทำอะไร |
|---|---|
| Esc | ปิดโดยไม่เลือกอะไร |
| Enter, ดับเบิลคลิก | เลือก (`choose()` ของวิวเอง) |

ปุ่มของวิวเองมาก่อน: `HistoryList` เลื่อนด้วยลูกศรและค้นหาขณะที่คุณพิมพ์

## ดูเพิ่มเติม

- [`DropDown` ในเอกสารอ้างอิงไลบรารี](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md), [TimeButton](time-button.md)
- [กล่องโต้ตอบและตัวควบคุม](../09-dialogs-and-controls.md)
