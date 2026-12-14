<!-- source: ca34f140d756 -->
# MenuBar

Řada nabídek podél horního okraje obrazovky: `TMenuBar` z Turbo Vision. F10 nebo Alt+písmeno rozbalí nabídku. Její
nabídky jsou [SubMenu](#submenu-menuitem-a-menuline); každá drží položky, oddělovače a další podnabídky.

![Lišta nabídek s rozbalenou nabídkou File](../../en/widgets/shots/menu-bar.svg)

## Ve značkování

Nabídky se zapisují jako strom. Řádková forma drží každou položku na jednom řádku:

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

Dejte každé podnabídce `id`: podle něj ji Python najde (`main_menu.window`). Položky nabídky File zatím nejmenují
žádný příkaz, a proto se zobrazují zašedle: dejte každé `command=` takového příkazu, který vaše aplikace obsluhuje,
jak to dělá příklad v Pythonu níže.

## V Pythonu

`MenuBar` a `SubMenu` sdílejí stejné metody pro sestavování a změnu nabídek. Kotva (`before=`, `after=`) je
položka, její anglický popisek bez vlnovek, nebo příkaz.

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

Položka je povolená, dokud něco v aplikaci dokáže spustit její příkaz: blok `commands:` nebo obsluha
`on_<command>` na widgetu s fokusem či na některém z jeho rodičů.

Položky lze měnit za běhu aplikace:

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

| Widget | Co to je | Jeho řádky |
|---|---|---|
| `SubMenu` | Okno nabídky, na liště nebo uvnitř jiné nabídky | `text`, `id`, `tooltip`, `help_topic`; `after`/`before`, když ji okno přidává na lištu |
| `MenuItem` | Jedna položka žádající o příkaz | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | Oddělovač | žádné |

- Položka, jejíž příkaz právě nic nedokáže spustit, je zašedlá; položka bez `command` je v liště nabídek zašedlá
  vždy (místo toho na ni odpovídá [PopupMenu](popup-menu.md)).
- `key` se zobrazuje jen tehdy, když příkaz neváže žádná tabulka kláves; navázaná klávesa se čte z vazby.
- ✓ vedle položky je `checks()` příkazu; `ticked: True` ji zaškrtne bez ohledu na to.

## Klávesy

| Klávesa | Co dělá |
|---|---|
| F10 | Rozbalí první nabídku |
| Alt+písmeno | Rozbalí nabídku, jejíž popisek toto písmeno označuje |
| Left, Right | Sousední nabídka |
| Up, Down, Home, End | Pohyb v otevřené nabídce |
| Enter, písmeno | Spustí zvýrazněnou, nebo označenou položku |
| Esc | Zavře nabídku |

## Viz také

- [`MenuBar` v referenční příručce knihovny](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Okna a nabídky](../10-windows-and-menus.md)
