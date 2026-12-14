<!-- source: ced21dbcbf18 -->
# ScrollBar

แถบที่มีลูกศรที่ปลายแต่ละด้านและตัวเลื่อน (thumb) ที่แสดงว่ามุมมองอยู่ที่ใดในสิ่งที่ยาวกว่าตัวมันเอง: `TScrollBar` ของ Turbo Vision มันเป็นสิ่งที่ใช้กับเมาส์และไม่เคยรับแป้นพิมพ์ มุมมองที่อยู่ข้างมันเป็นผู้รับปุ่ม [ListViewer](list-viewer.md) มีแถบเลื่อนอยู่แล้ว หน้านี้สำหรับมุมมองที่คุณสร้างเอง

![แถบเลื่อนแนวตั้งและแนวนอนในกล่องโต้ตอบ](../../en/widgets/shots/scroll-bar.svg)

## ในมาร์กอัป

**แถบเลื่อนส่ง (emit) เหตุการณ์แทนที่จะเลื่อนตัวเอง** การคลิก การลาก หรือการหมุนล้อเมาส์จะยก `ScrollEvent` ที่มีค่าที่ขอมาด้วย เจ้าของเป็นผู้ตัดสินใจ และเลื่อนแถบ (และมุมมองของมัน) ด้วยการตั้งค่า `value`:

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.scroll_bar import ScrollBar

#: A page of a long text, and the bar beside it.
PageDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Page"

    ScrollBar:
        id: bar
        y: 1
        width: 1
        height: 7
        anchors:
            right: 1
        maximum: 100
        page: 10
        on_scroll: bar.value = event.value
```

`value` ที่ถูกผูก (`value: parent.top`) เป็นรูปแบบที่ใช้กันตามปกติ: ตัวจัดการจะเลื่อนสิ่งที่มันผูกอยู่แทน

## ใน Python

<!-- shot: 44x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.scroll_bar import ScrollBar, ScrollEvent


def example() -> Dialog:
    dialog = Dialog(title="Page", modal_width=40, modal_height=12)
    down = ScrollBar(parent=dialog, x=37, y=1, width=1, height=7, maximum=100, value=40, page=10)
    ScrollBar(parent=dialog, x=2, y=5, width=30, height=1, orientation="horizontal", maximum=100, value=75, page=10)

    async def scrolled(event: ScrollEvent) -> bool:
        down.value = event.value      # the owner decides; the bar does not move itself
        return True

    down.on_scroll = scrolled
    return dialog
```

`await bar.scroll_to(value)` ขอสิ่งเดียวกันจากโค้ด: มันส่งเหตุการณ์ และไม่เลื่อนอะไรเลย

## พร็อพเพอร์ตี

| พร็อพเพอร์ตี | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` หรือ `horizontal` |
| `value` | `0` | ตำแหน่งที่มุมมองเริ่ม ตั้งแต่ 0 ถึง `maximum` |
| `maximum` | `0` | `value` ที่มากที่สุด ศูนย์: ไม่มีอะไรให้เลื่อน รางเต็มและไม่มีตัวเลื่อน |
| `page` | `1` | ระยะที่การคลิกบนรางเลื่อนไป และความยาวที่วาดตัวเลื่อน |
| `step` | `1` | ระยะที่การคลิกบนลูกศรเลื่อนไป |

| พร็อพเพอร์ตีสไตล์ | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `chars` | ของเทอร์มินัล | อักขระที่ใช้วาดลูกศร ราง และตัวเลื่อน |

ส่วน (part) ของมันคือ `arrow` และ `thumb` เพื่อให้สไตล์ชีตกำหนดสีแยกจากรางได้

## เหตุการณ์และเมาส์

| เหตุการณ์ | สิ่งที่ส่งมา | เมื่อใด |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: ตำแหน่งที่ผู้ใช้ขอให้ไป | การคลิก การลากตัวเลื่อน การหมุนล้อเมาส์ |

- การกดบนลูกศรเลื่อนทีละ `step` บนรางเลื่อนทีละ `page` และทั้งสองจะทำซ้ำขณะที่กดค้างไว้เหนือส่วนที่กด
- การกดบนตัวเลื่อนจะลากมัน: แถบจะยึดเมาส์ไว้จนกว่าจะปล่อย
- ล้อเมาส์เลื่อนสามขั้นต่อหนึ่งจังหวะ

## ดูเพิ่มเติม

- [`ScrollBar` ในเอกสารอ้างอิงไลบรารี](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [เหตุการณ์ คำสั่ง และปุ่ม](../05-events-commands-keys.md)
