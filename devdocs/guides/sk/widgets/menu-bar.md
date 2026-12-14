<!-- source: ca34f140d756 -->
# MenuBar

Rad ponúk pozdĺž horného okraja obrazovky: `TMenuBar` z Turbo Vision. F10 alebo Alt+písmeno rozbalí ponuku. Jej
ponuky sú [SubMenu](#submenu-menuitem-a-menuline); každá obsahuje položky, oddeľovače a ďalšie podponuky.

![Lišta ponúk s rozbalenou ponukou File](../../en/widgets/shots/menu-bar.svg)

## V značkovaní

Ponuky sa píšu ako strom. Riadkový zápis drží každú položku na jednom riadku:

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

Každej podponuke dajte `id`: podľa neho ju nájde Python (`main_menu.window`).
Položky ponuky File zatiaľ neuvádzajú žiadny príkaz, preto sú zošedené: dajte každej `command=` príkazu, ktorý vaša
aplikácia spracúva, ako to robí príklad v Pythone nižšie.

## V Pythone

`MenuBar` a `SubMenu` zdieľajú rovnaké metódy na tvorbu a zmenu ponúk. Kotvou (`before=`, `after=`) je položka, jej
anglický popis bez vlnoviek alebo príkaz.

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

Položka je povolená, kým jej príkaz dokáže v aplikácii niečo spustiť: blok `commands:` alebo obsluha
`on_<command>` na widgete s fokusom alebo na niektorom z jeho rodičov.

Položky sa dajú meniť za behu aplikácie:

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

## SubMenu, MenuItem a MenuLine

| Widget | Čo to je | Jeho riadky |
|---|---|---|
| `SubMenu` | Rámček ponuky, na lište alebo vnútri inej ponuky | `text`, `id`, `tooltip`, `help_topic`; `after`/`before`, keď ju okno pridáva na lištu |
| `MenuItem` | Jedna položka, ktorá žiada príkaz | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | Oddeľovač | žiadne |

- Položka, ktorej príkaz práve nič nedokáže spustiť, je zošedená; položka bez `command` je na lište ponúk zošedená
  vždy ([PopupMenu](popup-menu.md) ňou naopak odpovedá).
- `key` sa zobrazuje len dovtedy, kým príkaz neviaže žiadna tabuľka klávesov; viazaný kláves sa prečíta z väzby.
- ✓ vedľa položky je `checks()` príkazu; `ticked: True` ju zaškrtne bez ohľadu na to.

## Klávesy

| Kláves | Čo robí |
|---|---|
| F10 | Rozbalí prvú ponuku |
| Alt+písmeno | Rozbalí ponuku, ktorej popis má toto písmeno vyznačené |
| Left, Right | Susedná ponuka |
| Up, Down, Home, End | Pohyb v otvorenej ponuke |
| Enter, písmeno | Spustí zvýraznenú, resp. vyznačenú položku |
| Esc | Zavrie ponuku |

## Pozri tiež

- [`MenuBar` v referenčnej príručke knižnice](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Okná a ponuky](../10-windows-and-menus.md)
