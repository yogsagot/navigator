<!-- source: cb0792a55b81 -->
# ContextMenu

En widgets egen meny, öppnad där användaren pekar på den: ett högerklick, Menu-tangenten eller Shift+F10. En avvikelse:
DOS Navigator och Turbo Vision hade ingen. Två delar: `ContextMenu`, en [SubMenu](menu-bar.md#submenu-menuitem-och-menuline)
deklarerad som barn till den widget den hör till, som aldrig går med i menyraden; och `ContextMenuHost`, den mixin som
öppnar den i en [PopupMenu](popup-menu.md) och kör det valda kommandot från värden.

![En lista i ett fönster med sin snabbmeny öppen över en rad](../../en/widgets/shots/context-menu.svg)

## I märkspråket

Ett [Window](window.md) behöver ingen mixin: dess `local_menu` är menyn det öppnar. Ange där ett `ContextMenu`-barn,
eller en `SubMenu` som menyraden också visar, så att de två är en och samma lista:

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

En [InputLine](input-line.md) har egna *Klipp ut*, *Kopiera*, *Klistra in*, *Rensa* och *Markera allt*.

## I Python

Varje annan widget blandar in `ContextMenuHost` och har ett `ContextMenu`-barn:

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

Det valda kommandot körs från värden, inte från det som hade tangentbordet, så värdens `on_*`-hanterare och
`commands:` svarar på det.

## Krokarna

En värd kan åsidosätta dessa; var och en har ett standardbeteende.

| Metod | Standard | Vad det är |
|---|---|---|
| `context_menu()` | det första synliga `ContextMenu`-barnet | Menyn att visa nu, eller None för ingen. Åsidosätt för att bygga en som beror på vad som är under pekaren. |
| `prepare_context(x, y)` | ingenting | Flytta värdens egen markör till ett klick, innan rutan öppnas. |
| `context_point()` | under textmarkören, annars `(1, 1)` | Var tangentbordet öppnar rutan. |
| `context_focus` | `True` | Om värden får tangentbordet när menyn öppnas. |

En värd som ger högerknappen en annan betydelse returnerar None från `context_menu()` för ett klick.

Annan kod lägger till poster till varje värd av en klass med `contribute(HostClass, add)`, där `add(host, menu)` lägger
till dem; de tas bort igen när rutan stängs, och `withdraw()` tar tillbaka bidraget.

## Tangenter

| Tangent | Vad den gör |
|---|---|
| Högerklick | Förbered vid pekaren och öppna sedan menyn där |
| Menu, Shift+F10 | Kommandot `ShowContextMenu`: öppna den vid `context_point()` |

I rutan är tangenterna en [PopupMenu](popup-menu.md)s, och högerknappen väljer också.

## Se även

- [`ContextMenu` i biblioteksreferensen](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu),
  [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [Fönster och menyer](../10-windows-and-menus.md)
