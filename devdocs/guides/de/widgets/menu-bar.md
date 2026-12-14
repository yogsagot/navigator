<!-- source: ca34f140d756 -->
# MenuBar

Die Reihe der Menüs am oberen Bildschirmrand: `TMenuBar` von Turbo Vision. F10 oder Alt+Buchstabe klappt ein Menü herunter. Seine Menüs sind [SubMenus](#submenu-menuitem-und-menuline); jedes enthält Einträge, Trennlinien und weitere Untermenüs.

![Eine Menüleiste mit heruntergeklapptem File-Menü](../../en/widgets/shots/menu-bar.svg)

## In Markup

Menüs werden als Baum geschrieben. Die Inline-Form hält jeden Eintrag auf einer Zeile:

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

Geben Sie jedem Untermenü eine `id`: Darüber findet Python es (`main_menu.window`). Die File-Einträge nennen noch keinen Befehl und erscheinen daher ausgegraut: Geben Sie jedem das `command=` eines Befehls, den Ihre Anwendung behandelt, wie es das Python-Beispiel unten tut.

## In Python

`MenuBar` und `SubMenu` teilen sich dieselben Methoden zum Aufbauen und Ändern von Menüs. Ein Anker (`before=`, `after=`) ist ein Eintrag, seine englische Beschriftung ohne Tilden oder ein Befehl.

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

Ein Eintrag ist aktiviert, solange etwas in der Anwendung seinen Befehl ausführen kann: ein `commands:`-Block oder ein `on_<command>`-Handler am fokussierten Widget oder an einem seiner Eltern.

Einträge lassen sich ändern, während die Anwendung läuft:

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

## SubMenu, MenuItem und MenuLine

| Widget | Bedeutung | Seine Zeilen |
|---|---|---|
| `SubMenu` | Ein Menüfeld, auf der Leiste oder in einem anderen Menü | `text`, `id`, `tooltip`, `help_topic`; `after`/`before`, wenn ein Fenster es der Leiste hinzufügt |
| `MenuItem` | Ein Eintrag, der einen Befehl anfordert | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | Eine Trennlinie | keine |

- Ein Eintrag, dessen Befehl gerade nichts ausführen kann, ist ausgegraut; ein Eintrag ohne `command` ist in einer Menüleiste immer ausgegraut (ein [PopupMenu](popup-menu.md) antwortet stattdessen mit ihm).
- `key` wird nur angezeigt, solange keine Tastentabelle den Befehl bindet; eine gebundene Taste wird aus der Bindung abgelesen.
- Ein ✓ neben einem Eintrag ist das `checks()` des Befehls; `ticked: True` setzt das Häkchen unabhängig davon.

## Tasten

| Taste | Wirkung |
|---|---|
| F10 | Das erste Menü herunterklappen |
| Alt+Buchstabe | Das Menü herunterklappen, dessen Beschriftung diesen Buchstaben markiert |
| Left, Right | Das benachbarte Menü |
| Up, Down, Home, End | Im offenen Menü bewegen |
| Enter, Buchstabe | Den hervorgehobenen bzw. den markierten Eintrag ausführen |
| Esc | Das Menü schließen |

## Siehe auch

- [`MenuBar` in der Bibliotheksreferenz](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Fenster und Menüs](../10-windows-and-menus.md)
