<!-- source: ca7062c22550 -->
# MenuBox

เมนูหนึ่งที่เปิดอยู่: คอลัมน์ของรายการในกรอบ โดยมีรายการหนึ่งถูกเลือก วาดแบบเดียวกับที่ `TMenuBox.Draw` ของ Turbo Vision วาด [MenuBar](menu-bar.md) เปิดมันลงมาใต้ป้ายของตน และ [PopupMenu](popup-menu.md) เปิดมันที่ใดก็ได้ `MenuBox` คือสิ่งที่ทั้งสองวาด และไม่รับปุ่มใดเอง

![กล่องเมนูชื่อ "Edit" รายการที่สองถูกเลือกและอีกรายการหนึ่งเป็นสีเทา](../../en/widgets/shots/menu-box.svg)

แอปพลิเคชันแทบไม่สร้างกล่องเมนูเอง: มันเขียน [SubMenu](menu-bar.md#submenu-menuitem-และ-menuline) แล้วให้แถบหรือป๊อปอัปเปิดมัน สร้างกล่องโดยตรงเมื่อต้องการวาดเมนูที่ไม่รับคีย์บอร์ด เช่น ภาพตัวอย่าง

## ในมาร์กอัป

สิ่งที่กล่องแสดงคือรายการของ `SubMenu` ส่วนตัวกล่องเองถูกสร้างโดยผู้ที่เปิดมัน:

```nml
from navml.widgets.dialog.commands import ClipboardCopy, ClipboardCut, ClipboardPaste
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: The entries an Edit box shows.
EditMenu(SubMenu):
    text: "~E~dit"
    MenuItem: text='Cu~t~', command=ClipboardCut
    MenuItem: text='~C~opy', command=ClipboardCopy
    MenuItem: text='~P~aste', command=ClipboardPaste
```

## ใน Python

<!-- shot: 32x10 -->
```python
from navml.widgets.dialog.commands import ClipboardCopy, ClipboardCut, ClipboardPaste, SelectAll
from navml.widgets.menu.menu_box import MenuBox
from navml.widgets.menu.sub_menu import SubMenu


def example() -> MenuBox:
    menu = SubMenu(text="~E~dit")
    menu.add_item("Cu~t~", ClipboardCut, key="Shift-Del")
    menu.add_item("~C~opy", ClipboardCopy, key="Ctrl-Ins")
    menu.add_item("~P~aste", ClipboardPaste, key="Shift-Ins").disabled = True
    menu.add_line()
    menu.add_item("Select ~a~ll", SelectAll)
    box = MenuBox(menu, title="Edit")
    width, height = MenuBox.measure(menu, title="Edit")
    box.pin_rect(2, 1, width, height)    # a box keeps the size it is opened with
    box.current = 1
    return box
```

`MenuBox.measure(menu)` คือ `(width, height)` ที่กล่องสำหรับ *menu* ใช้: รายการที่กว้างที่สุดบวกหก บวกปุ่มของมันและช่องว่างสองช่อง ไม่น้อยกว่าสิบ แถวละหนึ่งรายการ บวกสองแถวสำหรับกรอบ กล่องที่เปิดด้วยความสูงน้อยกว่านั้นจะเลื่อนได้ โดยมี `▲` และ `▼` บนกรอบตรงที่รายการถูกซ่อนอยู่

## พร็อพเพอร์ตี

| ชื่อ | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `menu` | `None` | `SubMenu` ที่แสดง เป็นอาร์กิวเมนต์แรกของคอนสตรักเตอร์ |
| `current` | `-1` | รายการที่ถูกเลือก เป็นดัชนีใน `entries()` และ -1 หมายถึงไม่มี |
| `title` | `""` | ป้ายที่อยู่กึ่งกลางกรอบด้านบน กล่องจะขยายให้พอใส่ |
| `footer` | `""` | ป้ายที่อยู่กึ่งกลางกรอบด้านล่าง |
| `behind` | `None` | วิดเจ็ตที่มุมมองของมันตัดสินว่ารายการใดเปิดใช้งาน |
| `shadow` | `True` | ทอดเงาแบบ Turbo Vision |

รายการจะเป็นสีเทาเมื่อเป็น `disabled` หรือไม่มีสิ่งใดเรียกใช้คำสั่งของมันได้จาก `behind` ตัวสลับที่เปิดอยู่จะมีเครื่องหมาย `√` ส่วน (part) ของมันสำหรับสไตล์ชีต: `MenuBox::item` และ `MenuBox::hotkey` แต่ละส่วนมี `:selected` และ `:disabled`

## ปุ่ม

ไม่มี: แถบหรือป๊อปอัปที่เปิดมันเป็นผู้เลื่อน `current` และเลือก `step(delta)`, `move(delta)` และ `page(delta)` คือวิธีที่พวกมันใช้เลื่อน โดยข้ามเส้นคั่น

## ดูเพิ่มเติม

- [`MenuBox` ในเอกสารอ้างอิงไลบรารี](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [หน้าต่างและเมนู](../10-windows-and-menus.md)
