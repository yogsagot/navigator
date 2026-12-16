<!-- source: ca34f140d756 -->
# MenuBar

Röð valmynda efst á skjánum: `TMenuBar` Turbo Vision. F10 eða Alt+stafur dregur valmynd niður. Valmyndir hennar eru
[SubMenus](#submenu-menuitem-og-menuline); hver geymir atriði, skillínur og frekari undirvalmyndir.

![Valmyndastika með valmyndina File dregna niður](../../en/widgets/shots/menu-bar.svg)

## Í ívafi

Valmyndir eru skrifaðar sem tré. Innfellda formið heldur hverju atriði á einni línu:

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

Gefðu hverri undirvalmynd `id`: þannig finnur Python hana (`main_menu.window`).
Atriðin í File nefna enga skipun enn, svo þau birtast gráuð: gefðu hverju þeirra `command=` skipunar sem forritið
þitt meðhöndlar, eins og Python-dæmið hér fyrir neðan gerir.

## Í Python

`MenuBar` og `SubMenu` deila sömu aðferðum til að byggja og breyta valmyndum. Akkeri (`before=`, `after=`) er atriði,
ensk yfirskrift þess án tilda, eða skipun.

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

Atriði er virkt meðan eitthvað í forritinu getur keyrt skipun þess: kubbur `commands:`, eða meðhöndlari
`on_<command>` á viðmótshlutanum með fókus eða einhverju foreldri hans.

Atriðum má breyta meðan forritið keyrir:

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

## SubMenu, MenuItem og MenuLine

| Viðmótshluti | Hvað hann er | Línur hans |
|---|---|---|
| `SubMenu` | Valmyndarkassi, á stikunni eða inni í annarri valmynd | `text`, `id`, `tooltip`, `help_topic`; `after`/`before` þegar gluggi bætir henni á stikuna |
| `MenuItem` | Eitt atriði sem biður um skipun | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | Skillína | engar |

- Atriði sem enginn getur keyrt skipunina fyrir í augnablikinu er gráað; atriði án `command` er alltaf gráað á
  valmyndastiku (en [PopupMenu](popup-menu.md) svarar með því).
- `key` er aðeins sýndur meðan engin lyklatafla bindur skipunina; bundinn lykill er lesinn af bindingunni.
- ✓ við atriði er `checks()` skipunarinnar; `ticked: True` hakar við það óháð því.

## Lyklar

| Lykill | Hvað hann gerir |
|---|---|
| F10 | Dregur fyrstu valmyndina niður |
| Alt+stafur | Dregur niður valmyndina sem merkir þann staf í yfirskrift sinni |
| Left, Right | Næsta valmynd við hliðina |
| Up, Down, Home, End | Færist í opnu valmyndinni |
| Enter, stafur | Keyrir auðkennda atriðið, eða það merkta |
| Esc | Lokar valmyndinni |

## Sjá einnig

- [`MenuBar` í uppflettiriti forritasafns](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Gluggar og valmyndir](../10-windows-and-menus.md)
