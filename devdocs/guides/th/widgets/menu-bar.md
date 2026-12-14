<!-- source: ca34f140d756 -->
# MenuBar

แถวของเมนูตามด้านบนของหน้าจอ: `TMenuBar` ของ Turbo Vision ปุ่ม F10 หรือ Alt+ตัวอักษรจะดึงเมนูลงมา เมนูของมันคือ [SubMenu](#submenu-menuitem-และ-menuline) แต่ละอันมีไอเท็ม เส้นคั่น และเมนูย่อยต่อไปอีก

![แถบเมนูที่ดึงเมนู File ลงมา](../../en/widgets/shots/menu-bar.svg)

## ในมาร์กอัป

เมนูถูกเขียนเป็นต้นไม้ รูปแบบอินไลน์ทำให้แต่ละรายการอยู่บนบรรทัดเดียว:

```nml
from navml.commands import CascadeWindows, CloseWindow, NextWindow, TileWindows, ZoomWindow
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: The application's menu.
MainMenu(MenuBar):
    SubMenu: text='~F~ile'
        id: file
        MenuItem: text='~O~pen...', key='F3'
        MenuItem: text='~S~ave', key='F2'
        MenuLine:
        MenuItem: text='E~x~it', key='Alt-X'
    SubMenu: text='~W~indow'
        id: window
        tooltip: "Arrange and switch windows"
        MenuItem: text='~Z~oom', command=ZoomWindow
        MenuItem: text='~N~ext', command=NextWindow
        MenuLine:
        MenuItem: text='~T~ile', command=TileWindows
        MenuItem: text='C~a~scade', command=CascadeWindows
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
```

ให้ `id` แก่เมนูย่อยทุกอัน: เป็นวิธีที่ Python ใช้ค้นหามัน (`main_menu.window`) ไอเท็มใน File ยังไม่ได้ระบุคำสั่ง จึงแสดงเป็นสีเทา: ให้ `command=` แก่แต่ละไอเท็มเป็นคำสั่งที่แอปพลิเคชันของคุณจัดการ ดังที่ตัวอย่าง Python ด้านล่างทำ

## ใน Python

`MenuBar` และ `SubMenu` ใช้เมธอดชุดเดียวกันในการสร้างและเปลี่ยนเมนู จุดยึด (`before=`, `after=`) คือรายการเมนู ป้ายภาษาอังกฤษของมันที่ไม่มีเครื่องหมายทิลเดอ หรือคำสั่ง

<!-- shot: 60x10 -->
```python
from navkit.commands import Command
from navml.commands import NextWindow, ZoomWindow
from navml.widgets.menu.menu_bar import MenuBar


class Open(Command):
    title = "Open"


class Save(Command):
    title = "Save"


class SaveAs(Command):
    title = "Save as"


class Exit(Command):
    title = "Exit"


def example() -> MenuBar:
    bar = MenuBar(width=60, height=1)
    file = bar.add_submenu("~F~ile")
    file.add_item("~O~pen...", Open, key="F3")
    file.add_item("~S~ave", Save, key="F2")
    file.add_line()
    file.add_item("E~x~it", Exit, key="Alt-X")
    file.add_item("Save ~a~s...", SaveAs, after="Save")
    window = bar.add_submenu("~W~indow")
    window.add_item("~Z~oom", ZoomWindow)
    window.add_item("~N~ext", NextWindow)
    return bar
```

ไอเท็มจะเปิดใช้งานขณะที่มีบางสิ่งในแอปพลิเคชันสามารถเรียกใช้คำสั่งของมันได้: บล็อก `commands:` หรือตัวจัดการ `on_<command>` บนวิดเจ็ตที่มีโฟกัสหรือพาเรนต์ตัวใดตัวหนึ่งของมัน

รายการเมนูเปลี่ยนได้ขณะที่แอปพลิเคชันทำงาน:

```python
from navml.widgets.menu.menu_bar import MenuBar

bar = MenuBar()
file = bar.add_submenu("~F~ile")
file.add_item("~O~pen", key="F3")
file.add_item("~Q~uit")
file.entry("Open").disabled = True    # greyed whatever its command says
file.entry("Quit").hidden = True      # left out of the box
file.remove_entry("Open")
```

## SubMenu, MenuItem และ MenuLine

| วิดเจ็ต | คืออะไร | บรรทัดของมัน |
|---|---|---|
| `SubMenu` | กล่องเมนู บนแถบหรือภายในเมนูอื่น | `text`, `id`, `tooltip`, `help_topic`; `after`/`before` เมื่อหน้าต่างเพิ่มมันลงในแถบ |
| `MenuItem` | รายการหนึ่งที่ขอคำสั่ง | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | เส้นคั่น | ไม่มี |

- ไอเท็มที่ไม่มีสิ่งใดเรียกใช้คำสั่งของมันได้ในขณะนี้จะเป็นสีเทา ไอเท็มที่ไม่มี `command` จะเป็นสีเทาเสมอในแถบเมนู ([PopupMenu](popup-menu.md) ตอบมันแทน)
- `key` แสดงเฉพาะขณะที่ไม่มีตารางปุ่มใดผูกคำสั่งนั้นไว้ ปุ่มที่ผูกไว้จะอ่านจากการผูกนั้น
- เครื่องหมาย ✓ ข้างไอเท็มคือ `checks()` ของคำสั่ง ส่วน `ticked: True` ทำเครื่องหมายไว้ไม่ว่าอย่างไร

## ปุ่ม

| ปุ่ม | ทำอะไร |
|---|---|
| F10 | ดึงเมนูแรกลงมา |
| Alt+ตัวอักษร | ดึงเมนูที่ป้ายของมันทำเครื่องหมายตัวอักษรนั้นลงมา |
| Left, Right | เมนูข้างเคียง |
| Up, Down, Home, End | เลื่อนในเมนูที่เปิดอยู่ |
| Enter, ตัวอักษร | เรียกใช้ไอเท็มที่ไฮไลต์ หรือไอเท็มที่ทำเครื่องหมาย |
| Esc | ปิดเมนู |

## ดูเพิ่มเติม

- [`MenuBar` ในเอกสารอ้างอิงไลบรารี](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [หน้าต่างและเมนู](../10-windows-and-menus.md)
