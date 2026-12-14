<!-- source: ca34f140d756 -->
# MenuBar

Vrstica menijev na vrhu zaslona: `TMenuBar` iz Turbo Visiona. F10 ali Alt+črka odpre meni. Njeni meniji so gradniki
[SubMenu](#submenu-menuitem-in-menuline); vsak vsebuje elemente, ločilne črte in nadaljnje podmenije.

![Menijska vrstica z odprtim menijem File](../../en/widgets/shots/menu-bar.svg)

## V oznakah

Meniji se zapišejo kot drevo. Vrstična oblika ohrani vsak vnos v eni vrstici:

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

Vsakemu podmeniju dajte `id`: po njem ga najde Python (`main_menu.window`). Elementi menija File še ne navajajo
nobenega ukaza, zato so prikazani sivo: vsakemu dajte `command=` ukaza, ki ga vaša aplikacija obravnava, kot to stori
spodnji primer v Pythonu.

## V Pythonu

`MenuBar` in `SubMenu` imata iste metode za gradnjo in spreminjanje menijev. Sidro (`before=`, `after=`) je vnos,
njegov angleški napis brez tild, ali ukaz.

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

Element je omogočen, dokler lahko nekaj v aplikaciji izvede njegov ukaz: blok `commands:` ali obravnavalnik
`on_<command>` na gradniku s fokusom ali na enem od njegovih staršev.

Vnose je mogoče spreminjati, medtem ko aplikacija teče:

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

## SubMenu, MenuItem in MenuLine

| Gradnik | Kaj je | Njegove vrstice |
|---|---|---|
| `SubMenu` | Okvir menija, v menijski vrstici ali znotraj drugega menija | `text`, `id`, `tooltip`, `help_topic`; `after`/`before`, ko ga okno doda v menijsko vrstico |
| `MenuItem` | En vnos, ki zahteva ukaz | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | Ločilna črta | nobene |

- Element, katerega ukaza trenutno ne more izvesti nič, je siv; element brez `command` je v menijski vrstici vedno
  siv (namesto tega ga obravnava [PopupMenu](popup-menu.md)).
- `key` je prikazan le, dokler nobena tabela tipk ne veže ukaza; vezana tipka se prebere iz vezave.
- ✓ ob elementu je ukazov `checks()`; `ticked: True` ga obkljuka ne glede na to.

## Tipke

| Tipka | Kaj naredi |
|---|---|
| F10 | Odpre prvi meni |
| Alt+črka | Odpre meni, katerega napis označuje to črko |
| Left, Right | Sosednji meni |
| Up, Down, Home, End | Premikanje po odprtem meniju |
| Enter, črka | Izvede označeni ali z dano črko označeni element |
| Esc | Zapre meni |

## Glejte tudi

- [`MenuBar` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Okna in meniji](../10-windows-and-menus.md)
