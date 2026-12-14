<!-- source: 3fe14bd186e9 -->
# TabView

หน้าต่าง ๆ ที่อยู่หลังแถวของแท็บ แสดงทีละหน้า: กล่องโต้ตอบที่เก็บการตั้งค่าหลายกลุ่ม ลูกทุกตัวเป็นหน้าหนึ่ง และแท็บของมันมีป้ายเป็น `title` ของหน้านั้น `TabPage` คือหน้าที่ไม่มีอะไรมากไปกว่านั้น: คอนเทนเนอร์ที่มีชื่อเรื่อง ซึ่งตัวควบคุมของมันยังคงใช้ id ของกล่องโต้ตอบ

![กล่องโต้ตอบที่มีสามแท็บ แสดงหน้า General อยู่](../../en/widgets/shots/tab-view.svg)

## ในมาร์กอัป

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.tab_view import TabView

#: Options, a page to a group.
OptionsDialog(Dialog):
    modal_width: 50
    modal_height: 13
    title: "Options"

    TabView:
        id: tabs
        y: 1
        height: 8
        anchors:
            left: 0
            right: 0
        tooltips: ["How it starts", "What it shows", "Where files go"]

        TabPage:
            id: general
            title: "General"

            CheckBoxes:
                id: startup
                x: 2
                y: 2
                height: 2
                anchors:
                    right: 2
                items: ["~R~estore the desktop", "~S~how the clock"]

        TabPage:
            id: display
            title: "Display"

        TabPage:
            id: paths
            title: "Paths"

            Field:
                id: temp
                x: 2
                y: 2
                anchors:
                    right: 2
                label_text: "~T~emporary"
                label_width: 11
```

แถวแรกของหน้าคือเส้นฐานของแท็บ: จัดวางตัวควบคุมของหน้าตั้งแต่ `y: 1` ลงไป เหมือนในกล่องโต้ตอบที่แถวแรกเป็นกรอบ id ทุกตัวเป็นของกล่องโต้ตอบไม่ว่าจะอยู่บนหน้าใด (`dialog.temp.value`)

## ใน Python

<!-- shot: 56x16 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.tab_view import TabView


def example() -> Dialog:
    dialog = Dialog(title="Options", modal_width=50, modal_height=13)
    tabs = TabView(parent=dialog, x=0, y=1, width=50, height=8)
    general = TabPage(parent=tabs, title="General")
    CheckBoxes(parent=general, x=2, y=2, width=44, height=2,
               items=["~R~estore the desktop", "~S~how the clock"], value=0b10)
    TabPage(parent=tabs, title="Display")
    TabPage(parent=tabs, title="Paths")
    return dialog
```

วิดเจ็ตใดก็เป็นหน้าได้: คอมโพเนนต์ของคุณเองที่มีพร็อพเพอร์ตี `title` ใช้ได้ดีพอ ๆ กับ `TabPage` เปลี่ยนหน้าด้วย `tabs.select(index)` อย่ากำหนดค่าให้ `current`: `select` ยังซ่อนหน้าอื่น ๆ และย้ายคีย์บอร์ดไปด้วย

## พร็อพเพอร์ตี

| พร็อพเพอร์ตี | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `current` | `0` | ดัชนีของหน้าที่แสดง เปลี่ยนด้วย `select()` |
| `side` | `"top"` | `top`: แท็บแบบมีกรอบอยู่เหนือหน้า `left`: คอลัมน์ของแท็บอยู่ข้างหน้า `simple`: ป้ายเปล่า ๆ อยู่เหนือเส้น |
| `tooltips` | `[]` | คำแนะนำเครื่องมือ (tooltip) ของแต่ละแท็บ ตามลำดับเดียวกับหน้า |
| `joins_frame` | `False` | ปลายทั้งสองของแถบแท็บอยู่บนกรอบของพาเรนต์หรือไม่ โดยบรรจบกับกรอบเป็นรูปตัว T |
| `TabPage.title` | `""` | ป้ายบนแท็บของหน้า |

พร็อพเพอร์ตีสไตล์: `border` (`single`) สำหรับแท็บและเส้นฐาน ส่วน (part) `::tab`, `::selected`, `::arrow` และ `::current`

| เมธอด | ทำอะไร |
|---|---|
| `select(index)` | แสดงหน้า *index* เพียงหน้าเดียวและให้คีย์บอร์ดแก่มัน |
| `pages` | หน้าต่าง ๆ ตามลำดับแท็บ |
| `page_of(widget)` | หน้าที่วิดเจ็ตอยู่ |

## ปุ่ม

| ปุ่ม | ทำอะไร |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | หน้าถัดไปหรือก่อนหน้า จากที่ใดก็ได้บนหน้า (รวมถึง Ctrl+Tab, Ctrl+Shift+Tab) |
| PgDn, PgUp | เหมือนกัน เว้นแต่ตัวควบคุมที่มีคีย์บอร์ดจะรับปุ่มเหล่านี้ไว้เอง |
| Left, Right, Home, End | เมื่อคีย์บอร์ดอยู่บนแถบแท็บ: ไปแท็บอื่น |
| Tab | จากแถบแท็บเข้าไปในหน้า ณ ตำแหน่งที่คีย์บอร์ดอยู่ครั้งล่าสุด |

แถบแท็บมาเป็นลำดับสุดท้ายในลำดับ Tab ของกล่องโต้ตอบ หลังปุ่มต่าง ๆ การคลิกที่แท็บจะเลือกแท็บนั้น แท็บที่ไม่พอดีจะเลื่อนได้ระหว่าง `←` และ `→`

## ดูเพิ่มเติม

- [`TabView` ในเอกสารอ้างอิงไลบรารี](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage` ในเอกสารอ้างอิงไลบรารี](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
