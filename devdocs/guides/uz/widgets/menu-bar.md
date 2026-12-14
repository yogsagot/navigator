<!-- source: ca34f140d756 -->
# MenuBar

Ekranning yuqori qismi boʻylab joylashgan menyular qatori: Turbo Vision ning `TMenuBar` i. F10 yoki Alt+harf menyuni
pastga ochadi. Uning menyulari [SubMenu](#submenu-menuitem-va-menuline) lardir; har biri bandlar, ajratgichlar va
yana ichki menyularni saqlaydi.

![File menyusi pastga ochilgan menyu satri](../../en/widgets/shots/menu-bar.svg)

## Belgilashda

Menyular daraxt shaklida yoziladi. Qator ichidagi (inline) shakl har bir yozuvni bitta satrda saqlaydi:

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

Har bir ichki menyuga `id` bering: Python uni shu orqali topadi (`main_menu.window`). File bandlari hali hech qanday
buyruqni nomlamaydi, shuning uchun ular kulrang koʻrinadi: har biriga ilovangiz bajaradigan buyruqning `command=`
ini bering, quyidagi Python misolida qilinganidek.

## Python da

`MenuBar` va `SubMenu` menyularni qurish va oʻzgartirish uchun bir xil metodlarga ega. Langar
(`before=`, `after=`) -- bu yozuv, uning tildasiz inglizcha sarlavhasi yoki buyruq.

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

Ilovadagi biror narsa band buyrugʻini bajara olar ekan, band yoqilgan boʻladi: `commands:` bloki yoki fokusdagi
vidjetdagi yoxud uning ota-vidjetlaridan biridagi `on_<command>` ishlovchisi.

Yozuvlarni ilova ishlab turganda oʻzgartirish mumkin:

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

## SubMenu, MenuItem va MenuLine

| Vidjet | Nima u | Uning qatorlari |
|---|---|---|
| `SubMenu` | Menyu qutisi, satrda yoki boshqa menyu ichida | `text`, `id`, `tooltip`, `help_topic`; oyna uni satrga qoʻshganda `after`/`before` |
| `MenuItem` | Buyruq soʻraydigan bitta yozuv | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | Ajratgich | yoʻq |

- Buyrugʻini hozir hech narsa bajara olmaydigan band kulrang boʻladi; `command` siz band menyu satrida doim kulrang
  boʻladi ([PopupMenu](popup-menu.md) esa uning oʻrniga shu band bilan javob beradi).
- `key` faqat hech bir tugmalar jadvali buyruqqa tugma biriktirmagan paytda koʻrsatiladi; biriktirilgan tugma
  biriktirishning oʻzidan oʻqiladi.
- Band yonidagi ✓ -- buyruqning `checks()` i; `ticked: True` uni har qanday holatda belgilaydi.

## Tugmalar

| Tugma | Nima qiladi |
|---|---|
| F10 | Birinchi menyuni pastga ochish |
| Alt+harf | Sarlavhasida shu harf belgilangan menyuni pastga ochish |
| Left, Right | Qoʻshni menyu |
| Up, Down, Home, End | Ochiq menyuda harakatlanish |
| Enter, harf | Ajratilgan yoki harfi belgilangan bandni bajarish |
| Esc | Menyuni yopish |

## Shuningdek qarang

- [`MenuBar` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Oynalar va menyular](../10-windows-and-menus.md)
