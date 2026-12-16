<!-- source: ca34f140d756 -->
# MenuBar

Rreshti i menyve përgjatë pjesës së sipërme të ekranit: `TMenuBar` i Turbo Vision. F10 ose Alt+shkronja hap një meny
poshtë. Menytë e tij janë [SubMenu](#submenu-menuitem-dhe-menuline); secila mban zëra, ndarës dhe nënmeny të tjera.

![Një shirit menyje me menynë File të hapur poshtë](../../en/widgets/shots/menu-bar.svg)

## Në shënjim

Menytë shkruhen si pemë. Forma inline e mban çdo zë në një rresht:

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

Jepini çdo nënmenyje një `id`: kështu e gjen Python-i (`main_menu.window`).
Zërat e File nuk emërtojnë ende asnjë komandë, prandaj shfaqen gri: jepini secilit `command=` të një komande që e
trajton aplikacioni juaj, siç bën shembulli Python më poshtë.

## Në Python

`MenuBar` dhe `SubMenu` ndajnë të njëjtat metoda për ndërtimin dhe ndryshimin e menyve. Një pikë ankorimi (`before=`,
`after=`) është një zë, titulli i tij anglisht pa tilda, ose një komandë.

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

Një zë është i aktivizuar sa kohë që diçka në aplikacion mund ta ekzekutojë komandën e tij: një bllok `commands:`, ose
një trajtues `on_<command>` te widget-i i fokusuar ose te një nga prindërit e tij.

Zërat mund të ndryshohen ndërsa aplikacioni po ekzekutohet:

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

## SubMenu, MenuItem dhe MenuLine

| Widget-i | Çfarë është | Rreshtat e tij |
|---|---|---|
| `SubMenu` | Një kuti menyje, në shirit ose brenda një menyje tjetër | `text`, `id`, `tooltip`, `help_topic`; `after`/`before` kur një dritare e shton në shirit |
| `MenuItem` | Një zë që kërkon një komandë | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | Një ndarës | asnjë |

- Një zë komandën e të cilit asgjë nuk mund ta ekzekutojë tani është gri; një zë pa `command` është gjithmonë gri në
  një shirit menyje (një [PopupMenu](popup-menu.md) përgjigjet me të në vend të kësaj).
- `key` shfaqet vetëm sa kohë që asnjë tabelë tastesh nuk e lidh komandën; një tast i lidhur lexohet nga lidhja.
- Një ✓ pranë një zëri është `checks()` i komandës; `ticked: True` e shënon pavarësisht kësaj.

## Tastet

| Tasti | Çfarë bën |
|---|---|
| F10 | Hap poshtë menynë e parë |
| Alt+shkronja | Hap poshtë menynë titulli i së cilës e shënon atë shkronjë |
| Left, Right | Menyja fqinje |
| Up, Down, Home, End | Lëvizje në menynë e hapur |
| Enter, shkronja | Ekzekuton zërin e theksuar, ose atë të shënuar |
| Esc | Mbyll menynë |

## Shihni edhe

- [`MenuBar` në referencën e bibliotekës](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Dritaret dhe menytë](../10-windows-and-menus.md)
