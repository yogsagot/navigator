<!-- source: cb0792a55b81 -->
# ContextMenu

เมนูของวิดเจ็ตเอง ซึ่งเปิดตรงจุดที่ผู้ใช้ชี้ไปที่วิดเจ็ต: คลิกขวา ปุ่ม Menu หรือ Shift+F10 นี่เป็นสิ่งที่ต่างจากต้นฉบับ: DOS Navigator และ Turbo Vision ไม่มีเมนูนี้ ประกอบด้วยสองส่วน: `ContextMenu` ซึ่งเป็น [SubMenu](menu-bar.md#submenu-menuitem-และ-menuline) ที่ประกาศเป็นลูกของวิดเจ็ตที่เป็นเจ้าของ และไม่เข้าร่วมแถบเมนูเลย และ `ContextMenuHost` ซึ่งเป็น mixin ที่เปิดเมนูนั้นใน [PopupMenu](popup-menu.md) และเรียกใช้คำสั่งที่เลือกจากโฮสต์

![รายการในหน้าต่างที่เปิดเมนูบริบทไว้เหนือแถวหนึ่ง](../../en/widgets/shots/context-menu.svg)

## ในมาร์กอัป

[Window](window.md) ไม่ต้องใช้ mixin: `local_menu` ของมันคือเมนูที่มันเปิด ระบุลูก `ContextMenu` ไว้ที่นั่น หรือระบุ `SubMenu` ที่แถบเมนูแสดงด้วย เพื่อให้ทั้งสองเป็นรายการเดียวกัน:

```nml
from navml.commands import CloseWindow, NextWindow, ZoomWindow
from navml.widgets.menu.context_menu import ContextMenu
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.window import Window

#: A window whose right click offers its own commands.
NotesWindow(Window):
    title: "Notes"
    local_menu: notes_menu

    ContextMenu:
        id: notes_menu
        MenuItem: text='~Z~oom', command=ZoomWindow
        MenuItem: text='~N~ext', command=NextWindow
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
```

[InputLine](input-line.md) มี ตัด, คัดลอก, วาง, ล้าง และ เลือกทั้งหมด เป็นของตัวเอง

## ใน Python

วิดเจ็ตอื่นใดผสม `ContextMenuHost` เข้ามาและถือลูก `ContextMenu` ไว้:

<!-- shot: 46x12 -->
```python
from navml.widgets import ContextMenu, ContextMenuHost, ListViewer, Window
from navml.widgets.dialog.commands import ClipboardCopy, SelectAll


class FileList(ContextMenuHost, ListViewer):
    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        menu = ContextMenu(parent=self)
        menu.add_item("~C~opy", ClipboardCopy, "Ctrl-Ins")
        menu.add_line()
        menu.add_item("Select ~a~ll", SelectAll)

    def prepare_context(self, x: int, y: int) -> None:
        index = self.index_at(x, y)          # move to the row clicked first
        if index is not None:
            self.cursor = index


def example() -> Window:
    window = Window(title="Files", x=2, y=1, width=36, height=10)
    files = FileList(parent=window, framed=False)
    files.pin_edges(left=1, right=1, top=1, bottom=1)
    files.items = ["notes.txt", "report.pdf", "photo.jpg", "backup.tar"]
    window.first_focus = files
    return window
```

คำสั่งที่เลือกจะทำงานจากโฮสต์ ไม่ใช่จากวิดเจ็ตที่ถือคีย์บอร์ดอยู่ ดังนั้นตัวจัดการ `on_*` และ `commands:` ของโฮสต์จะตอบคำสั่งนั้น

## ฮุก

โฮสต์อาจเขียนทับ (override) สิ่งเหล่านี้ได้ แต่ละตัวมีค่าเริ่มต้น

| เมธอด | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `context_menu()` | ลูก `ContextMenu` ตัวแรกที่มองเห็นได้ | เมนูที่จะแสดงตอนนี้ หรือ None ถ้าไม่มี เขียนทับเพื่อสร้างเมนูที่ขึ้นกับสิ่งที่อยู่ใต้ตัวชี้เมาส์ |
| `prepare_context(x, y)` | ไม่ทำอะไร | ย้ายเคอร์เซอร์ของโฮสต์เองไปยังจุดที่คลิก ก่อนกล่องเมนูจะเปิด |
| `context_point()` | ใต้เครื่องหมายแทรก (caret) มิฉะนั้น `(1, 1)` | จุดที่คีย์บอร์ดเปิดกล่องเมนู |
| `context_focus` | `True` | การเปิดเมนูให้คีย์บอร์ดแก่โฮสต์หรือไม่ |

โฮสต์ที่ให้ความหมายอื่นแก่ปุ่มขวาจะคืน None จาก `context_menu()` สำหรับการคลิก

โค้ดอื่นเพิ่มรายการให้ทุกโฮสต์ของคลาสหนึ่งได้ด้วย `contribute(HostClass, add)` โดย `add(host, menu)` เป็นผู้เพิ่มรายการ รายการเหล่านั้นถูกนำออกอีกครั้งเมื่อกล่องเมนูปิด และ `withdraw()` ถอนการเพิ่มนั้นกลับ

## ปุ่ม

| ปุ่ม | ทำอะไร |
|---|---|
| คลิกขวา | เตรียมที่ตำแหน่งตัวชี้เมาส์ แล้วเปิดเมนูที่นั่น |
| Menu, Shift+F10 | คำสั่ง `ShowContextMenu`: เปิดเมนูที่ `context_point()` |

ในกล่องเมนู ปุ่มต่าง ๆ เป็นของ [PopupMenu](popup-menu.md) และปุ่มขวาของเมาส์ก็ใช้เลือกได้ด้วย

## ดูเพิ่มเติม

- [`ContextMenu` ในเอกสารอ้างอิงไลบรารี](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu), [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [หน้าต่างและเมนู](../10-windows-and-menus.md)
