<!-- source: cb0792a55b81 -->
# ContextMenu

En widgets egen meny, åpnet der brukeren peker på den: et høyreklikk, Menu-tasten eller Shift+F10. Et avvik: DOS Navigator og Turbo Vision hadde ingen. To deler: `ContextMenu`, en [SubMenu](menu-bar.md#submenu-menuitem-og-menuline) deklarert som barn av widgeten den hører til, som aldri blir med i menylinjen; og `ContextMenuHost`, mixinen som åpner den i en [PopupMenu](popup-menu.md) og kjører den valgte kommandoen fra verten.

![En liste i et vindu med kontekstmenyen åpen over en rad](../../en/widgets/shots/context-menu.svg)

## I markering

Et [Window](window.md) trenger ingen mixin: dens `local_menu` er menyen den åpner. Angi et `ContextMenu`-barn der, eller en `SubMenu` som menylinjen også viser, slik at de to er én liste:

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

En [InputLine](input-line.md) har sine egne *Klipp ut*, *Kopier*, *Lim inn*, *Tøm* og *Merk alt*.

## I Python

Enhver annen widget blander inn `ContextMenuHost` og har et `ContextMenu`-barn:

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

Den valgte kommandoen kjøres fra verten, ikke fra det som hadde tastaturet, så vertens `on_*`-behandlere og `commands:` svarer på den.

## Krokene

En vert kan overstyre disse; hver har en standardverdi.

| Metode | Standard | Hva den er |
|---|---|---|
| `context_menu()` | det første synlige `ContextMenu`-barnet | Menyen som skal vises nå, eller None for ingen. Overstyr for å bygge en som avhenger av det som er under pekeren. |
| `prepare_context(x, y)` | ingenting | Flytter vertens egen markør til et klikk, før boksen åpnes. |
| `context_point()` | under skrivemerket, ellers `(1, 1)` | Hvor tastaturet åpner boksen. |
| `context_focus` | `True` | Om åpning av menyen gir verten tastaturet. |

En vert som gir høyre knapp en annen betydning, returnerer None fra `context_menu()` for et klikk.

Annen kode legger til valg hos alle verter av en klasse med `contribute(HostClass, add)`, der `add(host, menu)` legger dem til; de tas ut igjen når boksen lukkes, og `withdraw()` trekker bidraget tilbake.

## Taster

| Tast | Hva den gjør |
|---|---|
| Høyreklikk | Forbereder ved pekeren, og åpner så menyen der |
| Menu, Shift+F10 | Kommandoen `ShowContextMenu`: åpner den ved `context_point()` |

I boksen er tastene en [PopupMenu](popup-menu.md)s, og høyre knapp velger også.

## Se også

- [`ContextMenu` i bibliotekreferansen](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu),
  [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [Vinduer og menyer](../10-windows-and-menus.md)
