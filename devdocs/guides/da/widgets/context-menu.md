<!-- source: cb0792a55b81 -->
# ContextMenu

En widgets egen menu, åbnet der, hvor brugeren peger på den: et højreklik, Menu-tasten eller Shift+F10. En afvigelse:
DOS Navigator og Turbo Vision havde ingen. To dele: `ContextMenu`, en [SubMenu](menu-bar.md#submenu-menuitem-og-menuline)
erklæret som barn af den widget, den hører til, og som aldrig kommer med i menulinjen; og `ContextMenuHost`, den mixin,
der åbner den i en [PopupMenu](popup-menu.md) og kører den valgte kommando fra værten.

![En liste i et vindue med sin kontekstmenu åben over en række](../../en/widgets/shots/context-menu.svg)

## I markup

Et [Window](window.md) har ikke brug for nogen mixin: dets `local_menu` er den menu, det åbner. Navngiv et
`ContextMenu`-barn der, eller en `SubMenu`, som menulinjen også viser, så de to er én liste:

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

En [InputLine](input-line.md) har sine egne *Klip*, *Kopiér*, *Indsæt*, *Ryd* og *Markér alt*.

## I Python

Enhver anden widget blander `ContextMenuHost` ind og har et `ContextMenu`-barn:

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

Den valgte kommando kører fra værten, ikke fra det, der havde tastaturet, så værtens `on_*`-handlere og
`commands:` besvarer den.

## Hookene

En vært kan tilsidesætte disse; hver har en standard.

| Metode | Standard | Hvad den er |
|---|---|---|
| `context_menu()` | det første synlige `ContextMenu`-barn | Den menu, der skal vises nu, eller None for ingen. Tilsidesæt for at bygge en, der afhænger af, hvad der er under markøren. |
| `prepare_context(x, y)` | ingenting | Flyt værtens egen markør til et klik, før boksen åbner. |
| `context_point()` | under caret, ellers `(1, 1)` | Hvor tastaturet åbner boksen. |
| `context_focus` | `True` | Om åbningen af menuen giver værten tastaturet. |

En vært, der giver højre knap en anden betydning, returnerer None fra `context_menu()` ved et klik.

Anden kode tilføjer punkter til hver vært af en klasse med `contribute(HostClass, add)`, hvor `add(host, menu)`
tilføjer dem; de tages ud igen, når boksen lukker, og `withdraw()` trækker bidraget tilbage.

## Taster

| Tast | Hvad den gør |
|---|---|
| Højreklik | Forbered ved musemarkøren, og åbn så menuen der |
| Menu, Shift+F10 | Kommandoen `ShowContextMenu`: åbn den ved `context_point()` |

I boksen er tasterne en [PopupMenu](popup-menu.md)'s, og højre knap vælger også.

## Se også

- [`ContextMenu` i biblioteksreferencen](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu),
  [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [Vinduer og menuer](../10-windows-and-menus.md)
