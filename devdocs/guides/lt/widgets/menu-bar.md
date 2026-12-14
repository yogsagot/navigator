<!-- source: ca34f140d756 -->
# MenuBar

Meniu eilutė ekrano viršuje: Turbo Vision `TMenuBar`. F10 arba Alt+raidė išskleidžia meniu. Jos meniu yra
[SubMenu](#submenu-menuitem-ir-menuline); kiekvienas laiko elementus, skirtukus ir tolesnius pomeniu.

![Meniu juosta su išskleistu meniu File](../../en/widgets/shots/menu-bar.svg)

## Žymėjime

Meniu rašomi kaip medis. Vienos eilutės forma kiekvieną įrašą laiko vienoje eilutėje:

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

Kiekvienam pomeniu suteikite `id`: taip Python jį randa (`main_menu.window`).
File elementai dar nenurodo jokios komandos, todėl rodomi papilkinti: kiekvienam suteikite `command=` tokios
komandos, kurią jūsų programa apdoroja, kaip daro toliau pateiktas Python pavyzdys.

## Python kalba

`MenuBar` ir `SubMenu` turi tuos pačius meniu kūrimo ir keitimo metodus. Inkaras (`before=`, `after=`) yra įrašas,
jo angliška antraštė be tildžių arba komanda.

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

Elementas įjungtas, kol kažkas programoje gali vykdyti jo komandą: blokas `commands:` arba apdorojimo funkcija
`on_<command>` sufokusuotame valdiklyje ar viename iš jo tėvų.

Įrašus galima keisti programai veikiant:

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

## SubMenu, MenuItem ir MenuLine

| Valdiklis | Kas tai yra | Jo eilutės |
|---|---|---|
| `SubMenu` | Meniu langelis juostoje arba kito meniu viduje | `text`, `id`, `tooltip`, `help_topic`; `after`/`before`, kai langas jį prideda prie juostos |
| `MenuItem` | Vienas įrašas, prašantis komandos | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | Skirtukas | nėra |

- Elementas, kurio komandos šiuo metu niekas negali vykdyti, papilkinamas; elementas be `command` meniu juostoje
  visada papilkintas (vietoj to į jį atsako [PopupMenu](popup-menu.md)).
- `key` rodomas tik tol, kol jokia klavišų lentelė nepriskiria komandos; priskirtas klavišas nuskaitomas iš
  priskyrimo.
- ✓ šalia elemento yra komandos `checks()`; `ticked: True` jį pažymi bet kuriuo atveju.

## Klavišai

| Klavišas | Ką jis daro |
|---|---|
| F10 | Išskleidžia pirmąjį meniu |
| Alt+raidė | Išskleidžia meniu, kurio antraštė pažymi tą raidę |
| Left, Right | Gretimas meniu |
| Up, Down, Home, End | Juda atvertame meniu |
| Enter, raidė | Vykdo paryškintą arba pažymėtą elementą |
| Esc | Uždaro meniu |

## Taip pat žr.

- [`MenuBar` bibliotekos žinyne](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Langai ir meniu](../10-windows-and-menus.md)
