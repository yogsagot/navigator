<!-- source: ca34f140d756 -->
# MenuBar

La riga di menu lungo il bordo superiore dello schermo: il `TMenuBar` di Turbo Vision. F10 o Alt+lettera apre un
menu. I suoi menu sono [SubMenu](#submenu-menuitem-e-menuline); ciascuno contiene voci, separatori e altri
sottomenu.

![Una barra dei menu con il suo menu File aperto](../../en/widgets/shots/menu-bar.svg)

## Nel markup

I menu si scrivono come un albero. La forma in linea tiene ogni voce su una sola riga:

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

Dai a ogni sottomenu un `id`: è così che Python lo trova (`main_menu.window`).
Le voci di File non indicano ancora alcun comando, quindi appaiono in grigio: dai a ciascuna il `command=` di un
comando che la tua applicazione gestisce, come fa l'esempio Python qui sotto.

## In Python

`MenuBar` e `SubMenu` condividono gli stessi metodi per costruire e modificare i menu. Un punto di riferimento
(`before=`, `after=`) è una voce, la sua didascalia inglese senza tilde, oppure un comando.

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

Una voce è abilitata finché qualcosa nell'applicazione può eseguirne il comando: un blocco `commands:`, oppure un
gestore `on_<command>` sul widget con il focus o su uno dei suoi genitori.

Le voci si possono cambiare mentre l'applicazione è in esecuzione:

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

## SubMenu, MenuItem e MenuLine

| Widget | Che cos'è | Le sue righe |
|---|---|---|
| `SubMenu` | Un riquadro di menu, sulla barra o dentro un altro menu | `text`, `id`, `tooltip`, `help_topic`; `after`/`before` quando una finestra lo aggiunge alla barra |
| `MenuItem` | Una voce che chiede un comando | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | Un separatore | nessuna |

- Una voce il cui comando al momento nessuno può eseguire è in grigio; una voce senza `command` è sempre in grigio in
  una barra dei menu (un [PopupMenu](popup-menu.md) invece risponde con essa).
- `key` viene mostrato solo finché nessuna tabella dei tasti assegna il comando; un tasto assegnato viene letto
  dall'assegnazione.
- Un ✓ accanto a una voce è il `checks()` del comando; `ticked: True` la spunta in ogni caso.

## Tasti

| Tasto | Cosa fa |
|---|---|
| F10 | Apre il primo menu |
| Alt+lettera | Apre il menu la cui didascalia evidenzia quella lettera |
| Left, Right | Il menu adiacente |
| Up, Down, Home, End | Spostamento nel menu aperto |
| Enter, lettera | Esegue la voce evidenziata, o quella contrassegnata dalla lettera |
| Esc | Chiude il menu |

## Vedi anche

- [`MenuBar` nel riferimento della libreria](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Finestre e menu](../10-windows-and-menus.md)
