<!-- source: 420e7b47ef62 -->
# StackLayout

ลูกทุกตัวครอบคลุมพื้นที่ทั้งหมด ซ้อนทับกันทีละชั้น ลำดับของลูกคือลำดับการซ้อน: ตัวแรกถูกวาดก่อน เลย์เอาต์นี้ไม่วาดสิ่งใดเอง แสดงทีละชั้นโดยผูก `visible` ของชั้นอื่น ๆ ในตัวอย่างนี้ ปุ่มตัวเลือกเลือกว่าสแต็กจะแสดงรายการใด

![กล่องโต้ตอบที่มีปุ่มตัวเลือกสองปุ่มเหนือรายการ: สแต็กแสดงรายการที่ปุ่มแรกเลือก](../../en/widgets/shots/stack-layout.svg)

## ในมาร์กอัป

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.radio_buttons import RadioButtons
from navml.widgets.layout.stack_layout import StackLayout

#: One list or the other, in the same place.
ViewDialog(Dialog):
    modal_width: 40
    modal_height: 14
    title: "View"
    buttons: "ok"

    RadioButtons:
        id: view
        x: 2
        y: 2
        width: 36
        height: 1
        items: ["~F~olders", "F~i~les"]

    StackLayout:
        x: 2
        y: 4
        width: 36
        height: 5

        ListViewer:
            items: ["bin", "docs", "src"]
            visible: view.value == 0

        ListViewer:
            items: ["LICENSE", "Makefile", "README.md"]
            visible: view.value == 1
```

## ใน Python

`bind` คือสิ่งที่บรรทัดมาร์กอัปอย่าง `visible: view.value == 0` คอมไพล์ไปเป็น:

<!-- shot: 46x16 -->
```python
from navkit.reactive import bind
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.radio_buttons import RadioButtons
from navml.widgets.layout.stack_layout import StackLayout


def example() -> Dialog:
    dialog = Dialog(title="View", buttons="ok", modal_width=40, modal_height=14)
    view = RadioButtons(parent=dialog, x=2, y=2, width=36, height=1, items=["~F~olders", "F~i~les"])
    stack = StackLayout(parent=dialog, x=2, y=4, width=36, height=5)
    folders = ListViewer(parent=stack, items=["bin", "docs", "src"])
    files = ListViewer(parent=stack, items=["LICENSE", "Makefile", "README.md"])
    folders.visible = bind(lambda w: view.value == 0)
    files.visible = bind(lambda w: view.value == 1)
    return dialog
```

ชั้นที่ซ่อนอยู่จะไม่ถูกวาดและไม่อยู่ในลำดับ Tab ดังนั้นคีย์บอร์ดจึงไปถึงเฉพาะชั้นที่แสดงอยู่เท่านั้น

## พร็อพเพอร์ตี

เลย์เอาต์นี้ไม่มีพร็อพเพอร์ตีของตัวเอง และคำใบ้ `basis` และ `grow` ของลูกจะถูกละเลย: ชั้นหนึ่งไม่มีส่วนแบ่งพื้นที่ให้ขอ ลูกที่มองเห็นได้ทุกตัวได้รับสี่เหลี่ยมทั้งหมดของเลย์เอาต์

## ดูเพิ่มเติม

- [`StackLayout` ในเอกสารอ้างอิงไลบรารี](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md) ซึ่งแสดงทีละหน้าหลังแท็บ
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [ค่ารีแอคทีฟ](../04-reactive.md)
