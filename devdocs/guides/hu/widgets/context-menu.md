<!-- source: cb0792a55b81 -->
# ContextMenu

Egy widget saját menüje, ott nyílik meg, ahová a felhasználó mutat rajta: jobb kattintásra, a Menu billentyűre vagy a
Shift+F10-re. Eltérés: a DOS Navigatorban és a Turbo Visionben nem volt ilyen. Két része van: a `ContextMenu`, egy
[SubMenu](menu-bar.md#submenu-menuitem-és-menuline), amelyet annak a widgetnek a gyermekeként deklarálnak, amelyhez
tartozik, és amely soha nem kerül a menüsorra; valamint a `ContextMenuHost`, az a mixin, amely egy
[PopupMenu](popup-menu.md)-ben megnyitja, és a választott parancsot a gazdától futtatja.

![Egy lista egy ablakban, helyi menüje nyitva egy sora fölött](../../en/widgets/shots/context-menu.svg)

## A jelölőnyelvben

Egy [Window](window.md)-nak nem kell mixin: a `local_menu` az a menü, amelyet megnyit. Nevezzen meg ott egy
`ContextMenu` gyermeket, vagy egy olyan `SubMenu`-t, amelyet a menüsor is mutat, így a kettő egyetlen lista:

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

Egy [InputLine](input-line.md)-nak saját Kivágás, Másolás, Beillesztés, Törlés és Mindet kijelöl pontja van.

## Pythonban

Bármely más widget belekeveri a `ContextMenuHost`-ot, és egy `ContextMenu` gyermeket tart:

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

A választott parancs a gazdától fut, nem attól, aminél a billentyűzet volt, így a gazda `on_*` kezelői és
`commands:`-a válaszolnak rá.

## A hookok

Egy gazda felülírhatja ezeket; mindegyiknek van alapértéke.

| Metódus | Alapérték | Mi ez |
|---|---|---|
| `context_menu()` | az első látható `ContextMenu` gyermek | A most mutatandó menü, vagy None, ha nincs. Írja felül, ha olyat akar felépíteni, amely attól függ, mi van a mutató alatt. |
| `prepare_context(x, y)` | semmi | A gazda saját kurzorát a kattintás helyére viszi, mielőtt a doboz megnyílik. |
| `context_point()` | a beszúrási jel alatt, különben `(1, 1)` | Ahol a billentyűzet a dobozt megnyitja. |
| `context_focus` | `True` | A menü megnyitása a gazdának adja-e a billentyűzetet. |

Az a gazda, amely a jobb gombnak más jelentést ad, kattintásra None-t ad vissza a `context_menu()`-ből.

Más kód egy osztály minden gazdájához hozzáadhat bejegyzéseket a `contribute(HostClass, add)`-dal, ahol az
`add(host, menu)` adja hozzá őket; a doboz bezárásakor ismét kikerülnek, a `withdraw()` pedig visszavonja a
hozzájárulást.

## Billentyűk

| Billentyű | Mit csinál |
|---|---|
| Jobb kattintás | Előkészít a mutatónál, majd ott megnyitja a menüt |
| Menu, Shift+F10 | A `ShowContextMenu` parancs: megnyitja a `context_point()`-nál |

A dobozban a billentyűk egy [PopupMenu](popup-menu.md) billentyűi, és a jobb gomb is választ.

## Lásd még

- [`ContextMenu` a könyvtári referenciában](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu),
  [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [Ablakok és menük](../10-windows-and-menus.md)
