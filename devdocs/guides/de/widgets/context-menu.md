<!-- source: cb0792a55b81 -->
# ContextMenu

Das eigene Menü eines Widgets, dort geöffnet, wo der Benutzer darauf zeigt: ein Rechtsklick, die Menütaste oder
Shift+F10. Eine Abweichung: DOS Navigator und Turbo Vision hatten keines. Zwei Teile: `ContextMenu`, ein
[SubMenu](menu-bar.md#submenu-menuitem-und-menuline), das als Kind des Widgets deklariert wird, zu dem es gehört, und
nie in die Menüleiste kommt; und `ContextMenuHost`, das Mixin, das es in einem [PopupMenu](popup-menu.md) öffnet und
den gewählten Befehl vom Host aus ausführt.

![Eine Liste in einem Fenster, ihr Kontextmenü über einer Zeile geöffnet](../../en/widgets/shots/context-menu.svg)

## In Markup

Ein [Window](window.md) braucht kein Mixin: Sein `local_menu` ist das Menü, das es öffnet. Nennen Sie dort ein
`ContextMenu`-Kind oder ein `SubMenu`, das auch die Leiste zeigt, sodass beide eine Liste sind:

```nml
from navml.commands import CloseWindow, NextWindow, ZoomWindow
from navml.widgets.menu.context_menu import ContextMenu
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.window import Window

#: A window whose right click offers its own commands.
NotesWindow(Window):
    title: "Notes"
    local_menu: notes_menu

    ContextMenu:
        id: notes_menu
        MenuItem: text='~Z~oom', command=ZoomWindow
        MenuItem: text='~N~ext', command=NextWindow
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
```

Eine [InputLine](input-line.md) hat eigene Einträge *Ausschneiden*, *Kopieren*, *Einfügen*, *Leeren* und *Alles
markieren*.

## In Python

Jedes andere Widget mischt `ContextMenuHost` ein und hält ein `ContextMenu`-Kind:

<!-- shot: 46x12 -->
```python
from navml.widgets import ContextMenu, ContextMenuHost, ListViewer, Window
from navml.widgets.dialog.commands import ClipboardCopy, SelectAll


class FileList(ContextMenuHost, ListViewer):
    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        menu = ContextMenu(parent=self)
        menu.add_item("~C~opy", ClipboardCopy, "Ctrl-Ins")
        menu.add_line()
        menu.add_item("Select ~a~ll", SelectAll)

    def prepare_context(self, x: int, y: int) -> None:
        index = self.index_at(x, y)          # move to the row clicked first
        if index is not None:
            self.cursor = index


def example() -> Window:
    window = Window(title="Files", x=2, y=1, width=36, height=10)
    files = FileList(parent=window, framed=False)
    files.pin_edges(left=1, right=1, top=1, bottom=1)
    files.items = ["notes.txt", "report.pdf", "photo.jpg", "backup.tar"]
    window.first_focus = files
    return window
```

Der gewählte Befehl läuft vom Host aus, nicht von dem, was gerade die Tastatur hatte, also beantworten ihn die
`on_*`-Handler und `commands:` des Hosts.

## Die Hooks

Ein Host darf diese überschreiben; jeder hat einen Standard.

| Methode | Standard | Bedeutung |
|---|---|---|
| `context_menu()` | das erste sichtbare `ContextMenu`-Kind | Das jetzt zu zeigende Menü, oder None für keines. Überschreiben Sie es, um eines zu bauen, das davon abhängt, was unter dem Zeiger liegt. |
| `prepare_context(x, y)` | nichts | Den eigenen Cursor des Hosts zu einem Klick bewegen, bevor der Kasten aufgeht. |
| `context_point()` | unter dem Caret, sonst `(1, 1)` | Wo die Tastatur den Kasten öffnet. |
| `context_focus` | `True` | Ob das Öffnen des Menüs dem Host die Tastatur gibt. |

Ein Host, der der rechten Taste eine andere Bedeutung gibt, gibt bei einem Klick None aus `context_menu()` zurück.

Anderer Code fügt allen Hosts einer Klasse Einträge mit `contribute(HostClass, add)` hinzu, wobei `add(host, menu)`
sie hinzufügt; sie werden wieder entfernt, wenn der Kasten schließt, und `withdraw()` nimmt den Beitrag zurück.

## Tasten

| Taste | Wirkung |
|---|---|
| Rechtsklick | Am Zeiger vorbereiten, dann das Menü dort öffnen |
| Menu, Shift+F10 | Der Befehl `ShowContextMenu`: es bei `context_point()` öffnen |

Im Kasten gelten die Tasten eines [PopupMenu](popup-menu.md), und auch die rechte Taste wählt.

## Siehe auch

- [`ContextMenu` in der Bibliotheksreferenz](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu),
  [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [Fenster und Menüs](../10-windows-and-menus.md)
