<!-- source: cb0792a55b81 -->
# ContextMenu

Widgetov vlastiti izbornik, otvoren ondje gdje korisnik pokazuje na njega: desnim klikom, tipkom Menu ili Shift+F10.
Odstupanje: DOS Navigator i Turbo Vision nisu ga imali. Dva dijela: `ContextMenu`,
[SubMenu](menu-bar.md#submenu-menuitem-i-menuline) deklariran kao dijete widgeta kojem pripada, koji se nikad ne
pridružuje traci izbornika; i `ContextMenuHost`, mixin koji ga otvara u [PopupMenu](popup-menu.md) i pokreće
odabranu naredbu iz domaćina.

![Popis u prozoru s kontekstnim izbornikom otvorenim iznad jednog retka](../../en/widgets/shots/context-menu.svg)

## U označavanju

[Window](window.md) ne treba mixin: njegov `local_menu` je izbornik koji otvara. Ondje navedite dijete
`ContextMenu`, ili `SubMenu` koji prikazuje i traka, pa su to jedan te isti popis:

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

[InputLine](input-line.md) ima vlastite *Izreži*, *Kopiraj*, *Zalijepi*, *Očisti* i *Odaberi sve*.

## U Pythonu

Svaki drugi widget umiješa `ContextMenuHost` i drži dijete `ContextMenu`:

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

Odabrana naredba pokreće se iz domaćina, a ne iz onoga što je imalo tipkovnicu, pa na nju odgovaraju domaćinovi
rukovatelji `on_*` i `commands:`.

## Kuke

Domaćin ih može nadjačati; svaka ima zadanu vrijednost.

| Metoda | Zadano | Što je |
|---|---|---|
| `context_menu()` | prvo vidljivo dijete `ContextMenu` | Izbornik koji se sad prikazuje, ili None ako nijedan. Nadjačajte je da biste izgradili izbornik koji ovisi o onome što je pod pokazivačem miša. |
| `prepare_context(x, y)` | ništa | Pomiče domaćinov vlastiti pokazivač na mjesto klika, prije nego što se okvir otvori. |
| `context_point()` | pod pokazivačem teksta, inače `(1, 1)` | Gdje tipkovnica otvara okvir. |
| `context_focus` | `True` | Daje li otvaranje izbornika domaćinu tipkovnicu. |

Domaćin koji desnoj tipki miša daje drugo značenje vraća None iz `context_menu()` za klik.

Drugi kod dodaje stavke svakom domaćinu neke klase pomoću `contribute(HostClass, add)`, gdje ih `add(host, menu)`
dodaje; ponovno se uklanjaju kad se okvir zatvori, a `withdraw()` povlači doprinos.

## Tipke

| Tipka | Što radi |
|---|---|
| Desni klik | Priprema na mjestu pokazivača miša, zatim ondje otvara izbornik |
| Menu, Shift+F10 | Naredba `ShowContextMenu`: otvara ga na `context_point()` |

U okviru vrijede tipke [PopupMenu](popup-menu.md), a odabire i desna tipka miša.

## Vidi također

- [`ContextMenu` u referentnom priručniku knjižnice](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu),
  [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [Prozori i izbornici](../10-windows-and-menus.md)
