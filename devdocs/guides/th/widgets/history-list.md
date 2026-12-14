<!-- source: 712ab3f62a2c -->
# HistoryList

รายการบรรทัดที่เคยพิมพ์ไว้ก่อน ซึ่งเปิดลงมาทับช่องป้อนข้อมูลโดยปุ่ม `▐↓▌` ที่อยู่ข้างมัน: `THistory` และ `THistoryWindow` ของ Turbo Vision คุณเป็นผู้วางปุ่ม ซึ่งเป็น `History` ส่วนรายการ ซึ่งเป็น `HistoryList` คือสิ่งที่ปุ่มเปิดขึ้นมา ปุ่มทุกปุ่มที่ระบุ `history_id` เดียวกันจะใช้รายการเดียวกัน ซึ่งเก็บไว้ในฐานข้อมูลข้ามเซสชัน

![กล่องโต้ตอบ "Find" ที่มีประวัติเปิดลงมาทับบรรทัด โดยเคอร์เซอร์อยู่บนรายการที่สอง](../../en/widgets/shots/history-list.svg)

## ในมาร์กอัป

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask what to look for, offering what was looked for before.
FindDialog(Dialog):
    modal_width: 44
    modal_height: 12
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~T~ext to find"
        link: text

    InputLine:
        id: text
        x: 3
        y: 3
        anchors:
            right: 6

    History:
        link: text
        history_id: "find"
        y: 3
        width: 3
        anchors:
            right: 3
```

ปุ่มอยู่ถัดจากบรรทัดของมันทันที และระบุบรรทัดนั้นด้วย `link` [Field](field.md) คือป้าย บรรทัด และปุ่มนี้รวมกันในตัวเดียว: แค่ใส่ `history_id: "find"` ให้ช่องก็พอ

## ใน Python

<!-- shot: 48x14 -->
```python
from navml.history import HISTORY
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    for earlier in ("TODO", "def render", "class Widget", "import asyncio"):
        HISTORY.add("find", earlier)          # newest first: "import asyncio" on top
    dialog = Dialog(title="Find", modal_width=44, modal_height=12)
    text = InputLine(parent=dialog, x=3, y=3, width=35, value="on_key")
    Label(parent=dialog, x=2, y=2, width=20, text="~T~ext to find", link=text)
    History(parent=dialog, x=38, y=3, width=3, link=text, history_id="find")
    return dialog
```

`HISTORY` คือที่เก็บที่ทุกปุ่มใช้: `add(id, text)` ใส่บรรทัดไว้บนสุด (รายการหนึ่งเก็บได้ยี่สิบบรรทัด ใหม่สุดอยู่ก่อน) `entries(id)` อ่านรายการหนึ่งกลับมา ส่วน `remove` และ `clear` ลืม รายการในภาพถูกเปิดลงมาโดย `History.open()` เช่นเดียวกับที่ Down ในบรรทัดทำ มันบันทึก `on_key` ของบรรทัดเองก่อน รายการจึงเปิดที่รายการที่สอง ซึ่งเป็นรายการก่อนหน้านั้น

ไม่ต้องทำอะไรเพิ่มเพื่อจดจำสิ่งที่พิมพ์: การยอมรับกล่องโต้ตอบจะบันทึกทุกบรรทัดที่มีประวัติ และการยกเลิกจะไม่บันทึกอะไรเลย เรียก `button.record()` เพื่อทำเอง

### ใช้รายการตายตัวแทน

ปุ่มที่ได้รับ `choices` จะเปิดรายการเหล่านั้นลงมาแทนประวัติ: เป็นรายการที่โปรแกรมส่งมาให้ เช่น ผู้ใช้ที่อาจโอนไฟล์ให้ได้ มันไม่บันทึกอะไร เปิดที่รายการที่บรรทัดมีอยู่แล้ว และการพิมพ์จะค้นหาในรายการ

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## พร็อพเพอร์ตี

`History` ซึ่งเป็นปุ่ม:

| พร็อพเพอร์ตี | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `link` | `None` | [InputLine](input-line.md) ที่มันจดจำและแทนที่ข้อความ |
| `history_id` | `""` | รายการใด ทุกปุ่มที่ระบุ id เดียวกันจะใช้รายการนั้นร่วมกัน |
| `choices` | `[]` | รายการตายตัวที่จะเปิดลงมาแทนประวัติ เมื่อไม่ว่าง |

`store` คือ `HistoryStore` ที่มันอ่าน ซึ่งเป็น `HISTORY` เว้นแต่โปรแกรมจะส่งตัวอื่นมาให้ `HistoryList` ที่มันเปิดลงมาเป็น [ListViewer](list-viewer.md) ที่กว้างกว่าบรรทัดด้านละหนึ่งคอลัมน์และสูงแปดแถว โดยถูกตัดให้อยู่ในกล่องโต้ตอบ

## เหตุการณ์และปุ่ม

| ปุ่ม | ทำอะไร |
|---|---|
| Down ในบรรทัด หรือคลิกที่ `▐↓▌` | บันทึกบรรทัดและเปิดรายการลงมา |
| Enter, ดับเบิลคลิก | ใส่รายการลงในบรรทัด โดยเลือกไว้ทั้งหมด การพิมพ์จึงแทนที่มัน |
| Esc | ปิดรายการ บรรทัดยังคงเหมือนเดิม |
| Del | ลืมรายการที่อยู่ใต้เคอร์เซอร์ (เฉพาะประวัติ) |
| การพิมพ์ | ค้นหาในรายการ `choices`: รายการแรกที่ขึ้นต้นเช่นนั้น |

## ดูเพิ่มเติม

- [`History` และ `HistoryList` ในเอกสารอ้างอิงไลบรารี](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [ฐานข้อมูล](../12-database.md)
