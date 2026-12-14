<!-- source: 7ab097e11283 -->
# Window

หน้าต่างมีกรอบบน [Desktop](desktop.md) ที่ผู้ใช้ลาก ปรับขนาด ขยาย และปิดได้: `TWindow` ของ Turbo Vision หน้าต่างซ้อนทับกันได้ หน้าต่างบนสุดเป็นหน้าต่างที่ใช้งานอยู่และถือคีย์บอร์ด

![หน้าต่างชื่อ "Bookmarks" ที่มีรายการอยู่ภายใน](../../en/widgets/shots/window.svg)

## ในมาร์กอัป

```nml
from navml.commands import CloseWindow
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: A list of bookmarks, in a window of its own.
BookmarkWindow(Window):
    title: "Bookmarks"
    help_topic: "bookmarks.md"
    x = 10
    y = 3
    width = 40
    height = 12
    min_width: 24
    first_focus: list

    keys:
        escape: CloseWindow

    ListViewer:
        id: list
        framed: False
        anchors:
            fill: 1
```

สี่เหลี่ยมของหน้าต่างเป็นสถานะ: การลาก การปรับขนาด และการขยาย จะกำหนดค่า `x`, `y`, `width` และ `height` ดังนั้นให้ค่าเริ่มต้นแก่พวกมันด้วย `=` ห้ามใช้การผูก (binding)

## ใน Python

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window


def example() -> Window:
    window = Window(title="Bookmarks", x=5, y=1, width=40, height=10, min_width=24)
    places = ListViewer(parent=window, framed=False)
    places.pin_edges(left=1, right=1, top=1, bottom=1)   # markup's `anchors: fill: 1`
    places.items = ["/home/user", "/etc", "/var/log", "/srv/backup", "/tmp"]
    window.first_focus = places
    return window
```

หน้าต่างจะแสดงเมื่อเปิดบนเดสก์ท็อป ซึ่งให้หมายเลขแก่มัน วางไว้บนสุด และให้คีย์บอร์ดแก่มัน:

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## พร็อพเพอร์ตี

| พร็อพเพอร์ตี | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `title` | `""` | แสดงอยู่กึ่งกลางขอบบน |
| `number` | `0` | ตำแหน่งของมันใน Win+1 .. Win+9 และในแถบหน้าต่าง (window strip) เดสก์ท็อปเป็นผู้กำหนด |
| `closable` | `True` | วาดไอคอน `[■]` หรือไม่ และไอคอนนั้นปิดหน้าต่างหรือไม่ |
| `zoomable` | `True` | วาดไอคอน `[↑]` หรือไม่ และการดับเบิลคลิกที่ชื่อเรื่องขยายหน้าต่างหรือไม่ |
| `resizable` | `True` | มุมขวาล่างเป็นจุดจับสำหรับปรับขนาดหรือไม่ |
| `tileable` | `True` | *หน้าต่าง > เรียงต่อกัน* และ *ซ้อนเหลื่อม* จัดเรียงหน้าต่างนี้หรือไม่ |
| `min_width`, `min_height` | `16`, `6` | ขนาดเล็กที่สุดที่การปรับขนาดทำได้ |
| `zoomed` | `False` | เต็มทั้งเดสก์ท็อป สลับด้วย `toggle_zoom()` ห้ามผูก |
| `first_focus` | `None` | ตัวควบคุมที่คีย์บอร์ดไปถึงทุกครั้งที่หน้าต่างกลายเป็นหน้าต่างที่ใช้งานอยู่ |
| `local_menu` | `None` | เมนูที่คลิกขวาหรือ Shift+F10 เปิดเหนือหน้าต่าง ดู [ContextMenu](context-menu.md) |
| `help_topic` | `""` | สิ่งที่ F1 แสดงขณะหน้าต่างใช้งานอยู่ |

หน้าต่างที่มีสิ่งที่อาจสูญหายจะคืน `True` จาก `must_ask()` และถามผู้ใช้ใน `ask_to_close()` ไอคอนปิด, Ctrl+F4, *ปิดทั้งหมด* และการออกจากโปรแกรม ล้วนผ่านเมธอดเหล่านี้

## ปุ่ม

ปุ่มของเดสก์ท็อปทำงานกับหน้าต่างที่ใช้งานอยู่:

| ปุ่ม | ทำอะไร |
|---|---|
| Ctrl+F5 | ปรับขนาดและย้าย: ปุ่มลูกศรย้าย, Shift+ลูกศรปรับขนาด, Enter คงไว้, Esc ยกเลิก |
| Alt+Z | ขยาย หรือกลับคืน |
| F9, Shift+F9 | หน้าต่างถัดไปหรือก่อนหน้า |
| Ctrl+F4 | ปิด |
| Alt+0 | รายการหน้าต่าง ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | หน้าต่างหมายเลขนั้น |

การลากที่ชื่อเรื่องจะย้ายหน้าต่าง การลากที่จุดจับจะปรับขนาด การคลิกที่ `[■]` จะปิดหน้าต่าง

## ดูเพิ่มเติม

- [`Window` ในเอกสารอ้างอิงไลบรารี](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [หน้าต่างและเมนู](../10-windows-and-menus.md)
