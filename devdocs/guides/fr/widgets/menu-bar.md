<!-- source: ca34f140d756 -->
# MenuBar

La rangée de menus en haut de l'écran : le `TMenuBar` de Turbo Vision. F10 ou Alt+lettre déroule un menu. Ses menus
sont des [SubMenu](#submenu-menuitem-et-menuline) ; chacun contient des entrées, des séparateurs et d'autres
sous-menus.

![Une barre de menus avec son menu File déroulé](../../en/widgets/shots/menu-bar.svg)

## En balisage

Les menus s'écrivent comme un arbre. La forme en ligne garde chaque entrée sur une seule ligne :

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

Donnez un `id` à chaque sous-menu : c'est ainsi que Python le trouve (`main_menu.window`). Les entrées de File ne
nomment encore aucune commande, elles apparaissent donc grisées : donnez à chacune le `command=` d'une commande que
votre application traite, comme le fait l'exemple Python ci-dessous.

## En Python

`MenuBar` et `SubMenu` partagent les mêmes méthodes pour construire et modifier les menus. Une ancre (`before=`,
`after=`) est une entrée, sa légende anglaise sans tildes, ou une commande.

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

Une entrée est activée tant que quelque chose dans l'application peut exécuter sa commande : un bloc `commands:`, ou
un gestionnaire `on_<command>` sur le widget qui a le focus ou l'un de ses parents.

Les entrées peuvent être modifiées pendant que l'application tourne :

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

## SubMenu, MenuItem et MenuLine

| Widget | Ce que c'est | Ses lignes |
|---|---|---|
| `SubMenu` | Une boîte de menu, sur la barre ou dans un autre menu | `text`, `id`, `tooltip`, `help_topic` ; `after`/`before` quand une fenêtre l'ajoute à la barre |
| `MenuItem` | Une entrée qui demande une commande | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | Un séparateur | aucune |

- Une entrée dont rien ne peut exécuter la commande en ce moment est grisée ; une entrée sans `command` est toujours
  grisée dans une barre de menus (un [PopupMenu](popup-menu.md) y répond à la place).
- `key` ne s'affiche que tant qu'aucune table de touches ne lie la commande ; une touche liée est lue dans la liaison.
- Une ✓ à côté d'une entrée vient du `checks()` de la commande ; `ticked: True` la coche quoi qu'il en soit.

## Touches

| Touche | Ce qu'elle fait |
|---|---|
| F10 | Dérouler le premier menu |
| Alt+lettre | Dérouler le menu dont la légende marque cette lettre |
| Left, Right | Le menu voisin |
| Up, Down, Home, End | Se déplacer dans le menu ouvert |
| Enter, lettre | Exécuter l'entrée mise en évidence, ou celle qui est marquée |
| Esc | Fermer le menu |

## Voir aussi

- [`MenuBar` dans la référence de la bibliothèque](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Fenêtres et menus](../10-windows-and-menus.md)
