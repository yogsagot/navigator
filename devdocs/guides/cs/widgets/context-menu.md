<!-- source: cb0792a55b81 -->
# ContextMenu

Vlastní nabídka widgetu, otevřená tam, kam na něj uživatel ukazuje: kliknutím pravým tlačítkem, klávesou Menu nebo
Shift+F10. Odchylka: DOS Navigator ani Turbo Vision žádnou neměly. Dva díly: `ContextMenu`,
[SubMenu](menu-bar.md#submenu-menuitem-a-menuline) deklarovaný jako potomek widgetu, k němuž patří, který se nikdy
nepřipojí k liště nabídek; a `ContextMenuHost`, mixin, který ji otevře v [PopupMenu](popup-menu.md) a vybraný příkaz
spustí z hostitele.

![Seznam v okně s místní nabídkou otevřenou nad řádkem](../../en/widgets/shots/context-menu.svg)

## Ve značkování

[Window](window.md) žádný mixin nepotřebuje: jeho `local_menu` je nabídka, kterou otevírá. Uveďte tam potomka
`ContextMenu`, nebo `SubMenu`, který ukazuje i lišta, a obojí bude jeden seznam:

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

[InputLine](input-line.md) má vlastní *Vyjmout*, *Kopírovat*, *Vložit*, *Vymazat* a *Vybrat vše*.

## V Pythonu

Každý jiný widget si přimíchá `ContextMenuHost` a drží potomka `ContextMenu`:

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

Vybraný příkaz se spouští z hostitele, ne z toho, co mělo klávesnici, takže na něj odpovídají obsluhy `on_*`
a `commands:` hostitele.

## Háčky

Hostitel je může přepsat; každý má výchozí chování.

| Metoda | Výchozí | Co to je |
|---|---|---|
| `context_menu()` | první viditelný potomek `ContextMenu` | Nabídka, která se má teď ukázat, nebo None pro žádnou. Přepište ji, aby sestavila nabídku podle toho, co je pod ukazatelem. |
| `prepare_context(x, y)` | nic | Přesune vlastní kurzor hostitele na místo kliknutí, než se okno otevře. |
| `context_point()` | pod textovým kurzorem, jinak `(1, 1)` | Kde okno otevře klávesnice. |
| `context_focus` | `True` | Zda otevření nabídky dá hostiteli klávesnici. |

Hostitel, který pravému tlačítku dává jiný význam, vrací pro kliknutí z `context_menu()` None.

Jiný kód přidává položky do každého hostitele určité třídy pomocí `contribute(HostClass, add)`, kde je přidá
`add(host, menu)`; když se okno zavře, zase se odeberou, a `withdraw()` příspěvek vezme zpět.

## Klávesy

| Klávesa | Co dělá |
|---|---|
| Kliknutí pravým tlačítkem | Připraví se na místě ukazatele a pak tam otevře nabídku |
| Menu, Shift+F10 | Příkaz `ShowContextMenu`: otevře ji v `context_point()` |

V okně nabídky platí klávesy [PopupMenu](popup-menu.md) a vybírá i pravé tlačítko.

## Viz také

- [`ContextMenu` v referenční příručce knihovny](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu),
  [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [Okna a nabídky](../10-windows-and-menus.md)
