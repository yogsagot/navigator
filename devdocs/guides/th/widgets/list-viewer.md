<!-- source: 5b7e60cc24ee -->
# ListViewer

รายการที่เลื่อนได้พร้อมเคอร์เซอร์ อยู่ภายในกรอบของตัวเอง: `TListViewer` ของ Turbo Vision มันวาดแถวของตัวเอง ดังนั้นแถวหนึ่งจึงเป็นค่าใดก็ได้ ไม่ใช่วิดเจ็ต แถบเลื่อนจะปรากฏบนกรอบด้านขวาเมื่อรายการยาวกว่าจำนวนแถวของมัน [TreeView](tree-view.md), [FileList](file-list.md) และ [HistoryList](history-list.md) เป็นรายการประเภทนี้

![รายการชุดสีในกล่องโต้ตอบ เคอร์เซอร์อยู่ที่ "nord"](../../en/widgets/shots/list-viewer.svg)

## ในมาร์กอัป

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

#: Pick a colour scheme.
SchemeDialog(Dialog):
    modal_width: 36
    modal_height: 14
    title: "Colour scheme"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~S~chemes"
        link: schemes

    ListViewer:
        id: schemes
        framed: False
        x: 3
        y: 3
        height: 6
        anchors:
            right: 3
        items: ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]
```

ในกล่องโต้ตอบ รายการจะไม่มีกรอบของตัวเอง (`framed: False`) เช่นเดียวกับใน DOS Navigator: กรอบของกล่องโต้ตอบก็เพียงพอแล้ว และแถบเลื่อนจะใช้คอลัมน์สุดท้าย `items` และ `cursor` ถูกเติมค่าเริ่มต้น ไม่เคยถูกผูก: รายการเลื่อนเคอร์เซอร์เอง และรายการจะต้องถูกแทนที่ ไม่ใช่แก้ไขในที่ จึงจะนับว่าเปลี่ยน (`schemes.items = [*schemes.items, "ember"]`)

## ใน Python

<!-- shot: 42x16 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

SCHEMES = ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]


def example() -> Dialog:
    dialog = Dialog(title="Colour scheme", modal_width=36, modal_height=14)
    schemes = ListViewer(parent=dialog, x=3, y=3, width=30, height=6, framed=False, items=SCHEMES, cursor=3)
    Label(parent=dialog, x=2, y=2, width=20, text="~S~chemes", link=schemes)
    schemes.focus()
    return dialog
```

`selected` คือรายการที่อยู่ใต้เคอร์เซอร์ (`schemes.selected == "nord"`) หรือ `None` ในรายการที่ว่าง

สิ่งที่แถวแสดง ป้ายบนกรอบ และความหมายของ Enter เป็นเมธอดที่เขียนทับ (override) ได้:

```python
from typing import Any

from navml.widgets.dialog.list_viewer import ListViewer


class SchemeList(ListViewer):
    def row_text(self, index: int, item: Any) -> str:
        return f" {index + 1}. {item}"       # str(item) by default

    def title_text(self) -> str:
        return "Schemes"                     # written into the top frame

    def footer_text(self) -> str:
        return f"{len(self.items)} schemes"  # written into the bottom frame

    async def choose(self) -> bool:
        """Enter, or a double click on a row: close the dialog with it."""
        self.parent.close(self.selected)
        return True
```

## พร็อพเพอร์ตี

| พร็อพเพอร์ตี | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `items` | `[]` | สิ่งที่แสดงในรายการ ถูกเติมค่าเริ่มต้น ไม่เคยถูกผูก ให้แทนที่มันเพื่อเปลี่ยน |
| `cursor` | `0` | แถวที่เคอร์เซอร์อยู่ ถูกเติมค่าเริ่มต้น ไม่เคยถูกผูก |
| `scroll` | `0` | แถวแรกที่แสดง มันตามเคอร์เซอร์เอง |
| `header` | `0` | จำนวนบรรทัดที่สงวนไว้ใต้กรอบด้านบน สำหรับหัวคอลัมน์ |
| `framed` | `True` | รายการวาดกรอบของตัวเองหรือไม่ ถ้าปิด แถบเลื่อนจะใช้คอลัมน์สุดท้าย |
| `tooltips` | `[]` | คำแนะนำเครื่องมือ (tooltip) หนึ่งรายการต่อหนึ่งไอเท็ม ตามลำดับของไอเท็ม |
| `page_keys` | `True` | PgUp และ PgDn เลื่อนรายการทีละหน้าหรือไม่ ถ้าปิด ปุ่มจะถูกส่งต่อออกไปด้านนอก (ไปยังมุมมองแท็บ) |
| `error` | `None` | ข้อความที่แสดงแทนแถว |

แถวเคอร์เซอร์จะแสดงเฉพาะขณะที่รายการมีคีย์บอร์ด

## ปุ่ม

| ปุ่ม | ทำอะไร |
|---|---|
| Up, Down | แถวก่อนหน้าหรือถัดไป |
| PgUp, PgDn | ขึ้นหรือลงหนึ่งหน้า |
| Home, End | แถวแรกหรือแถวสุดท้าย |
| Enter | `choose()`: ไม่ทำอะไร จนกว่าคลาสย่อยจะกำหนด |

การคลิกเลื่อนเคอร์เซอร์ และการกดปุ่มเมาส์ค้างไว้จะลากเคอร์เซอร์ โดยเลื่อนรายการเมื่อเลยขอบ ดับเบิลคลิกคือ `choose()` ล้อเมาส์เลื่อนครั้งละสามแถว

## ดูเพิ่มเติม

- [`ListViewer` ในเอกสารอ้างอิงไลบรารี](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [กล่องโต้ตอบและตัวควบคุม](../09-dialogs-and-controls.md)
