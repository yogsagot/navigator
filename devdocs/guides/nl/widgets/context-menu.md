<!-- source: cb0792a55b81 -->
# ContextMenu

Het eigen menu van een widget, geopend waar de gebruiker ernaar wijst: een rechtsklik, de Menu-toets of Shift+F10.
Een afwijking: DOS Navigator en Turbo Vision hadden er geen. Twee delen: `ContextMenu`, een
[SubMenu](menu-bar.md#submenu-menuitem-en-menuline) dat als kind van de widget waartoe het behoort wordt
gedeclareerd en nooit in de menubalk komt; en `ContextMenuHost`, de mixin die het in een
[PopupMenu](popup-menu.md) opent en de gekozen opdracht vanuit de host uitvoert.

![Een lijst in een venster met het contextmenu open boven een rij](../../en/widgets/shots/context-menu.svg)

## In opmaak

Een [Window](window.md) heeft geen mixin nodig: zijn `local_menu` is het menu dat het opent. Noem daar een kind
`ContextMenu`, of een `SubMenu` dat de menubalk ook toont, zodat de twee één lijst zijn:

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

Een [InputLine](input-line.md) heeft zelf *Knippen*, *Kopiëren*, *Plakken*, *Wissen* en *Alles selecteren*.

## In Python

Elke andere widget mengt `ContextMenuHost` in en heeft een kind `ContextMenu`:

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

De gekozen opdracht wordt vanuit de host uitgevoerd, niet vanuit wat het toetsenbord had, dus de `on_*`-handlers en
`commands:` van de host beantwoorden haar.

## De hooks

Een host kan deze overschrijven; elk heeft een standaard.

| Methode | Standaard | Wat het is |
|---|---|---|
| `context_menu()` | het eerste zichtbare kind `ContextMenu` | Het menu dat nu getoond wordt, of None voor geen. Overschrijf het om er een te bouwen dat afhangt van wat onder de aanwijzer ligt. |
| `prepare_context(x, y)` | niets | De eigen cursor van de host naar een klik verplaatsen, voordat het venster opent. |
| `context_point()` | onder de invoegpositie, anders `(1, 1)` | Waar het toetsenbord het venster opent. |
| `context_focus` | `True` | Of het openen van het menu de host het toetsenbord geeft. |

Een host die de rechterknop een andere betekenis geeft, geeft voor een klik None terug uit `context_menu()`.

Andere code voegt items toe aan elke host van een klasse met `contribute(HostClass, add)`, waarbij `add(host, menu)`
ze toevoegt; ze worden weer weggenomen wanneer het venster sluit, en `withdraw()` neemt de bijdrage terug.

## Toetsen

| Toets | Wat het doet |
|---|---|
| Rechtsklik | Voorbereiden bij de aanwijzer, dan het menu daar openen |
| Menu, Shift+F10 | De opdracht `ShowContextMenu`: het openen bij `context_point()` |

In het venster zijn de toetsen die van een [PopupMenu](popup-menu.md), en ook de rechterknop kiest.

## Zie ook

- [`ContextMenu` in de bibliotheekreferentie](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu),
  [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [Vensters en menu's](../10-windows-and-menus.md)
