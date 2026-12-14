<!-- source: f217fd9d443a -->
# WindowStrip

หน้าต่างของ [Desktop](desktop.md) ในบรรทัดเดียว เรียงตามหมายเลข โดยทำเครื่องหมายหน้าต่างบนสุด การคลิกที่หน้าต่างหนึ่งจะนำมันมาด้านหน้า และล้อเมาส์จะเลื่อนไปทีละหน้าต่าง Navigator วางมันไว้ที่ปลายขวาของแถบเมนู มันไม่วาดสิ่งใดขณะที่มีหน้าต่างน้อยกว่าสองหน้าต่าง เพราะหน้าต่างเดียวไม่มีวันถูกบัง

![แถบเมนูที่มีแถบหน้าต่าง (window strip) อยู่ที่ปลายขวา เหนือหน้าต่างสามหน้าต่าง](../../en/widgets/shots/window-strip.svg)

## ในมาร์กอัป

```nml
from navml.widgets.desktop import Desktop
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.window_strip import WindowStrip

#: A menu bar over a desktop, the windows listed at the bar's right end.
Screen:
    Desktop:
        id: desktop
        y: 1
        anchors:
            left: 0
            right: 0
            bottom: 0

    MenuBar:
        id: menu
        y: 0
        height: 1
        anchors:
            left: 0
            right: 0

    WindowStrip:
        desktop: desktop
        labels: True
        align: "right"
        y: 0
        height: 1
        anchors:
            left: 10
            right: 1
```

แถบหน้าต่างมาหลังแถบเมนู จึงวาดทับแถบเมนู

## ใน Python

<!-- shot: 60x12 -->
```python
from navkit.widget import Widget
from navml.widgets import Desktop, Window
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.window_strip import WindowStrip


def example() -> Widget:
    screen = Widget()
    desktop = Desktop(parent=screen)
    desktop.pin_rect(0, 1, 60, 11)
    for k, title in enumerate(("Notes", "Log", "Bookmarks")):
        desktop.open(Window(title=title, x=2 + 6 * k, y=1 + 2 * k, width=30, height=6))
    bar = MenuBar(parent=screen)
    bar.pin_rect(0, 0, 60, 1)
    bar.add_submenu("~F~ile")
    # Bound, not assigned: a plain parent lays an assigned rectangle out to its own size.
    strip = WindowStrip(parent=screen)
    strip.pin_rect(10, 0, 49, 1)
    strip.desktop = desktop
    strip.labels = True
    strip.align = "right"
    return screen
```

## พร็อพเพอร์ตี

| พร็อพเพอร์ตี | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `desktop` | `None` | เดสก์ท็อปที่แสดงรายการหน้าต่าง |
| `labels` | `False` | ชิป (chip) มี `short_name()` ของหน้าต่างต่อท้ายหมายเลขหรือไม่ |
| `align` | `"left"` | ชิปชิดปลายด้านใดของความกว้าง: `"left"` หรือ `"right"` |

ชื่อที่ยาวเกินความกว้างจะถูกตัดให้สั้นลงเท่า ๆ กัน จนเหลือเพียงหมายเลข ส่วนที่ยังไม่พอดีจะถูกนับไว้ที่ท้ายเป็น `+3` คำแนะนำเครื่องมือของชิปคือชื่อเต็มของหน้าต่างและปุ่มที่นำมันมาด้านหน้า

ส่วน (part) ของมันสำหรับสไตล์ชีต: `WindowStrip::chip` และ `WindowStrip::number` แต่ละส่วนมี `:selected` สำหรับหน้าต่างบนสุด

## เหตุการณ์และปุ่ม

มันไม่รับปุ่มใด การคลิกบนชิปจะทำให้หน้าต่างนั้นทำงาน ล้อเมาส์เหนือแถบจะนำหมายเลขถัดไปหรือก่อนหน้ามาด้านหน้า โดยวนจากหน้าต่างสุดท้ายกลับไปหน้าต่างแรก

## ดูเพิ่มเติม

- [`WindowStrip` ในเอกสารอ้างอิงไลบรารี](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [หน้าต่างและเมนู](../10-windows-and-menus.md)
