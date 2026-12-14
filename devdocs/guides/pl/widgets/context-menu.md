<!-- source: cb0792a55b81 -->
# ContextMenu

Własne menu widżetu, otwierane tam, gdzie użytkownik na niego wskazuje: kliknięciem prawym przyciskiem, klawiszem Menu
lub Shift+F10. Odstępstwo: DOS Navigator ani Turbo Vision go nie miały. Dwie części: `ContextMenu`,
[SubMenu](menu-bar.md#submenu-menuitem-i-menuline) zadeklarowane jako dziecko widżetu, do którego należy, i nigdy
niedołączane do paska menu; oraz `ContextMenuHost`, domieszka, która otwiera je w [PopupMenu](popup-menu.md)
i uruchamia wybrane polecenie z gospodarza.

![Lista w oknie z menu kontekstowym otwartym nad wierszem](../../en/widgets/shots/context-menu.svg)

## W znacznikach

[Window](window.md) nie potrzebuje domieszki: jego `local_menu` to menu, które otwiera. Wskazuje się tam dziecko
`ContextMenu` albo `SubMenu`, które pokazuje też pasek menu, tak że oba są jedną listą:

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

[InputLine](input-line.md) ma własne pozycje Wytnij, Kopiuj, Wklej, Wyczyść i Zaznacz wszystko.

## W Pythonie

Każdy inny widżet dołącza domieszkę `ContextMenuHost` i ma dziecko `ContextMenu`:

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

Wybrane polecenie jest uruchamiane z gospodarza, a nie z tego, co miało klawiaturę, więc odpowiadają na nie procedury
obsługi `on_*` gospodarza i jego `commands:`.

## Haki

Gospodarz może je przesłonić; każdy ma wartość domyślną.

| Metoda | Domyślnie | Co to jest |
|---|---|---|
| `context_menu()` | pierwsze widoczne dziecko `ContextMenu` | Menu do pokazania teraz albo None, gdy żadne. Przesłania się ją, by zbudować menu zależne od tego, co jest pod wskaźnikiem. |
| `prepare_context(x, y)` | nic | Przesuwa własny kursor gospodarza do miejsca kliknięcia, zanim okienko się otworzy. |
| `context_point()` | pod karetką, inaczej `(1, 1)` | Miejsce, w którym klawiatura otwiera okienko. |
| `context_focus` | `True` | Czy otwarcie menu daje gospodarzowi klawiaturę. |

Gospodarz, który nadaje prawemu przyciskowi inne znaczenie, zwraca None z `context_menu()` dla kliknięcia.

Inny kod dodaje pozycje do każdego gospodarza danej klasy przez `contribute(HostClass, add)`, gdzie `add(host, menu)`
je dodaje; są usuwane, gdy okienko się zamyka, a `withdraw()` cofa ten wkład.

## Klawisze

| Klawisz | Co robi |
|---|---|
| Kliknięcie prawym przyciskiem | Przygotowuje w miejscu wskaźnika, potem tam otwiera menu |
| Menu, Shift+F10 | Polecenie `ShowContextMenu`: otwiera je w `context_point()` |

W okienku obowiązują klawisze [PopupMenu](popup-menu.md), a prawy przycisk też wybiera.

## Zobacz też

- [`ContextMenu` w dokumentacji biblioteki](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu),
  [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [Okna i menu](../10-windows-and-menus.md)
