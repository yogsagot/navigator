<!-- source: c47ab470ac06 -->
# DockLayout

ลูกที่ยึดชิดขอบ และส่วนที่เหลืออยู่ตรงกลางถูกเติมเต็ม ลูกแต่ละตัวบอกว่าจะอยู่ที่ใดด้วยคำใบ้สไตล์ (style hint) `dock` และหนาเท่าใดด้วย `basis` ของมัน ตัวมันเองไม่วาดอะไรเลย ในที่นี้มันถือรายการสองรายการและข้อความสองบรรทัดไว้ในกล่องโต้ตอบ

![กล่องโต้ตอบที่มีบรรทัดหนึ่งยึดด้านบน อีกบรรทัดยึดด้านล่าง รายการหนึ่งอยู่ทางซ้าย และอีกรายการเติมส่วนที่เหลือ](../../en/widgets/shots/dock-layout.svg)

## ในมาร์กอัป

คำใบ้อยู่ในบล็อก `style:` ของลูก ลูกที่ยึดขอบจะตัดแถบของตัวเองออกจากพื้นที่ที่เหลือตามลำดับที่มันปรากฏ ดังนั้น `top` ตัวแรกจึงอยู่บนสุด และ `left` ที่ตามมาทีหลังจะเริ่มใต้มัน

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.dock_layout import DockLayout

#: A browser: folders on the left, their files filling the rest.
BrowseDialog(Dialog):
    modal_width: 50
    modal_height: 15
    title: "Browse"
    buttons: "ok"

    DockLayout:
        x: 2
        y: 2
        width: 46
        height: 8

        StaticText:
            text: "/home/user"
            style:
                dock: top
                basis: 1

        StaticText:
            text: "3 folders, 4 files"
            style:
                dock: bottom
                basis: 1

        ListViewer:
            id: folders
            items: ["bin", "docs", "src"]
            style:
                dock: left
                basis: 14

        ListViewer:
            id: files
            items: ["LICENSE", "Makefile", "README.md", "setup.cfg"]
```

## ใน Python

คำใบ้เดียวกันกำหนดด้วย `merge_style` ในรูปแมปปิงหรือสตริงการประกาศ:

<!-- shot: 56x17 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.dock_layout import DockLayout


def example() -> Dialog:
    dialog = Dialog(title="Browse", buttons="ok", modal_width=50, modal_height=15)
    dock = DockLayout(parent=dialog, x=2, y=2, width=46, height=8)
    path = StaticText(parent=dock, text="/home/user")
    path.merge_style({"dock": "top", "basis": 1})
    count = StaticText(parent=dock, text="3 folders, 4 files")
    count.merge_style("dock: bottom; basis: 1")
    folders = ListViewer(parent=dock, items=["bin", "docs", "src"])
    folders.merge_style({"dock": "left", "basis": 14})
    ListViewer(parent=dock, items=["LICENSE", "Makefile", "README.md", "setup.cfg"])  # fills the rest
    return dialog
```

## คำใบ้ที่อ่านจากลูกแต่ละตัว

| คำใบ้ | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` หรือ `none` |
| `basis` | `0` | ความหนาของลูกตามขอบของมัน: เป็นแถวสำหรับ `top` และ `bottom` เป็นคอลัมน์สำหรับ `left` และ `right` |

- ลูก `fill` ทุกตัวได้สี่เหลี่ยมที่เหลือ**ชิ้นเดียวกัน** หลายตัวจึงกลายเป็นชั้นซ้อนกัน ตัวที่มาทีหลังวาดทับตัวก่อนหน้า ลูกเหล่านี้ถูกวางหลังขอบทุกด้าน ไม่ว่าจะอยู่ตรงไหนในหมู่ลูก
- `none` ไม่แตะเรขาคณิตของลูก: สำหรับสิ่งที่ลอยอยู่เหนือส่วนที่เหลือ
- ลูกที่ซ่อนอยู่ไม่ได้แถบ และลูกตัวอื่นจะใช้พื้นที่ของมันแทน

เลย์เอาต์ไม่มีพร็อพเพอร์ตีของตัวเอง

## ดูเพิ่มเติม

- [`DockLayout` ในเอกสารอ้างอิงไลบรารี](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md)
- [กล่องโต้ตอบและตัวควบคุม](../09-dialogs-and-controls.md#เลย์เอาต์)
