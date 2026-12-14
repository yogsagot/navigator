<!-- source: cb0792a55b81 -->
# ContextMenu

Lasten meni gradnika, odprt tam, kamor uporabnik nanj pokaže: z desnim klikom, tipko Menu ali Shift+F10. Odstop od
izvirnika: DOS Navigator in Turbo Vision ga nista imela. Dva dela: `ContextMenu`, [SubMenu](menu-bar.md#submenu-menuitem-in-menuline),
deklariran kot otrok gradnika, kateremu pripada, ki se nikoli ne pridruži menijski vrstici; in `ContextMenuHost`,
mešalni razred (mixin), ki ga odpre v [PopupMenu](popup-menu.md) in iz gostitelja zažene izbrani ukaz.

![Seznam v oknu z odprtim kontekstnim menijem nad vrstico](../../en/widgets/shots/context-menu.svg)

## V oznakah

[Window](window.md) ne potrebuje mešalnega razreda: njegov `local_menu` je meni, ki ga odpre. Tam navedite otroka
`ContextMenu` ali `SubMenu`, ki ga kaže tudi menijska vrstica, tako da sta oba en seznam:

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

[InputLine](input-line.md) ima lastne ukaze *Izreži*, *Kopiraj*, *Prilepi*, *Počisti* in *Izberi vse*.

## V Pythonu

Vsak drug gradnik vmeša `ContextMenuHost` in ima otroka `ContextMenu`:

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

Izbrani ukaz se zažene iz gostitelja, ne iz tistega, kar je imelo tipkovnico, zato se nanj odzovejo gostiteljevi
obravnavalniki `on_*` in `commands:`.

## Kavlji

Gostitelj jih lahko prepiše; vsak ima privzeto vedenje.

| Metoda | Privzeto | Kaj je |
|---|---|---|
| `context_menu()` | prvi vidni otrok `ContextMenu` | Meni, ki naj se pokaže zdaj, ali None, če nobenega. Prepišite ga, da zgradite meni, ki je odvisen od tega, kar je pod kazalcem miške. |
| `prepare_context(x, y)` | nič | Premakne gostiteljev lastni kazalec na mesto klika, preden se polje odpre. |
| `context_point()` | pod kazalcem besedila, sicer `(1, 1)` | Kje tipkovnica odpre polje. |
| `context_focus` | `True` | Ali odprtje menija da gostitelju tipkovnico. |

Gostitelj, ki desnemu gumbu da drug pomen, za klik vrne None iz `context_menu()`.

Druga koda doda vnose vsakemu gostitelju nekega razreda s `contribute(HostClass, add)`, kjer jih doda
`add(host, menu)`; ko se polje zapre, se spet odstranijo, `withdraw()` pa prispevek prekliče.

## Tipke

| Tipka | Kaj naredi |
|---|---|
| Desni klik | Pripravi na mestu kazalca miške, nato tam odpre meni |
| Menu, Shift+F10 | Ukaz `ShowContextMenu`: odpre ga na `context_point()` |

V polju so tipke tiste iz [PopupMenu](popup-menu.md), izbira pa tudi desni gumb.

## Glejte tudi

- [`ContextMenu` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu),
  [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [Okna in meniji](../10-windows-and-menus.md)
