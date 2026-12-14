<!-- source: 2dc25dfcc489 -->
# PopupMenu

กล่องเมนูที่เปิดขึ้นเองตามลำพัง ที่ใดก็ได้ และตอบด้วยรายการที่ถูกเลือก: `TMenuPopup` ของ Turbo Vision ซึ่ง DOS Navigator ใช้เสนออักษรไดรฟ์บนพาเนล มันทำงานแบบเดียวกับกล่องโต้ตอบ: `execute()` คืนค่า `MenuItem` ที่ถูกเลือก หรือ None เมื่อกด Esc

![ป๊อปอัปชื่อ "Go to" ที่มีเมนูย่อย Recent เปิดอยู่ข้าง ๆ](../../en/widgets/shots/popup-menu.svg)

รายการของมันไม่ต้องมีคำสั่ง: ป๊อปอัปตอบด้วยไอเท็ม แล้วผู้เรียกเป็นผู้ดำเนินการตามนั้น ไอเท็มที่ระบุคำสั่งไว้จะเป็นสีเทาขณะที่ไม่มีสิ่งใดเรียกใช้คำสั่งนั้นได้

## ในมาร์กอัป

รายการคือ `SubMenu` ซึ่งประกาศเหมือนเมนูอื่น ๆ ส่วนป๊อปอัปถูกสร้างและเรียกใช้จาก Python:

```nml
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: Where Go to can take a panel.
GoToMenu(SubMenu):
    text: "Go to"
    footer: "Ins add"
    MenuItem: text='~1~ /home/user'
    MenuItem: text='~2~ /etc'
    MenuItem: text='~3~ /var/log'
    MenuLine:
    SubMenu: text='~R~ecent'
        id: recent
        MenuItem: text='/srv/backup'
        MenuItem: text='/tmp'
```

## ใน Python

<!-- shot: 50x12 -->
```python
from navml.widgets.menu.popup_menu import PopupMenu
from navml.widgets.menu.sub_menu import SubMenu


def example() -> PopupMenu:
    menu = SubMenu()
    for key, path in enumerate(("/home/user", "/etc", "/var/log"), 1):
        menu.add_item(f"~{key}~ {path}")
    menu.add_line()
    recent = menu.add_submenu("~R~ecent")
    recent.add_item("/srv/backup")
    recent.add_item("/tmp")
    # The box's corner at 4, 1; Recent (entry 4) opened, its first entry selected.
    return PopupMenu(menu, 4, 1, title="Go to", submenu=(4, 0))
```

เรียกใช้มันจากงาน (task) ที่ตัวจัดการเริ่มไว้ ไม่ใช่ await ภายในตัวจัดการ แล้วอ่านคำตอบ:

```python
from navml.widgets.menu.popup_menu import PopupMenu


async def go_to(app, menu, panel) -> None:
    popup = PopupMenu(menu, 4, 1, title="Go to", keys=("insert",))
    chosen = await popup.execute(app)
    if popup.pressed == "insert":
        ...                                    # Ins closed it on popup.selected
    elif chosen is not None:
        panel.path = chosen.text.split(" ", 1)[-1]
```

## พร็อพเพอร์ตี

ทั้งหมดเป็นของคอนสตรักเตอร์: `PopupMenu(menu, x, y, *, ...)`

| อาร์กิวเมนต์ | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `menu` | `SubMenu` ว่าง | รายการต่าง ๆ |
| `x`, `y` | `0`, `0` | มุมซ้ายบนของกล่องบนหน้าจอ จะถูกเลื่อนกลับเข้าหน้าจอหากไม่พอดี |
| `current` | `-1` | รายการที่ถูกเลือกเมื่อเปิด -1 หมายถึงรายการแรกที่เลือกได้ |
| `title`, `footer` | `""` | ป้ายบนกรอบด้านบนและด้านล่างของกล่อง |
| `behind` | `None` | วิดเจ็ตที่มุมมองของมันตัดสินว่าคำสั่งของรายการเปิดใช้งานหรือไม่ |
| `keys` | `()` | ปุ่มที่ปิดกล่องที่รายการที่ถูกเลือก `pressed` บอกว่าปุ่มใด `selected` บอกว่าที่ใด |
| `buttons` | `("left",)` | ปุ่มเมาส์ที่ใช้เลือก เมนูบริบทเพิ่ม `"right"` |
| `submenu` | `None` | `(index, current)`: เมนูย่อยของกล่องแรกที่จะเปิดทันที และรายการที่จะเลือกในเมนูนั้น |
| `hints` | `()` | สิ่งที่แถบปุ่มแสดงขณะที่ป๊อปอัปเปิดอยู่ เป็นคู่ `(label, caption)` |
| `help_topic` | `""` | สิ่งที่ F1 แสดงเมื่อรายการที่ถูกเลือกไม่ได้ระบุหัวข้อ |

หลังจากปิด `selected` คือดัชนีของรายการที่ถูกเลือกไว้ และ `pressed` คือปุ่มใน `keys` ที่ปิดมัน หรือ None กล่องที่สูงกว่าหน้าจอจะถูกตัดให้พอดีและเลื่อนได้

## ปุ่ม

| ปุ่ม | ทำอะไร |
|---|---|
| Up, Down, Home, End | เลื่อน โดยข้ามเส้นคั่นและวนรอบ |
| PgUp, PgDn | เลื่อนเท่าความสูงของกล่อง เมื่อกล่องเลื่อนได้ |
| Enter, ตัวอักษรที่ทำเครื่องหมาย | เลือก เมนูย่อยจะเปิดข้างรายการของมัน |
| Right, Left | เปิดเมนูย่อยที่ถูกเลือก ปิดกล่องบนสุด |
| Esc | ปิดกล่องบนสุด กล่องสุดท้ายตอบ None |
| F1 | วิธีใช้: `help_topic` ของรายการที่ถูกเลือก |

การคลิกเลือกสิ่งที่ปล่อยปุ่มเมาส์อยู่บนนั้น การกดนอกกล่องทั้งหมดจะปิดป๊อปอัป

## ดูเพิ่มเติม

- [`PopupMenu` ในเอกสารอ้างอิงไลบรารี](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [หน้าต่างและเมนู](../10-windows-and-menus.md)
