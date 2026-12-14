<!-- source: cb0792a55b81 -->
# ContextMenu

Meniul propriu al unui widget, deschis acolo unde utilizatorul arată spre el: un clic dreapta, tasta Menu sau Shift+F10. O abatere: DOS Navigator și Turbo Vision nu aveau așa ceva. Două piese: `ContextMenu`, un [SubMenu](menu-bar.md#submenu-menuitem-și-menuline) declarat ca un copil al widgetului căruia îi aparține, care nu intră niciodată în bara de meniu; și `ContextMenuHost`, mixinul care îl deschide într-un [PopupMenu](popup-menu.md) și rulează comanda aleasă din gazdă.

![O listă într-o fereastră, cu meniul contextual deschis deasupra unui rând](../../en/widgets/shots/context-menu.svg)

## În marcaj

O [Window](window.md) nu are nevoie de mixin: `local_menu` al ei este meniul pe care îl deschide. Numiți acolo un copil `ContextMenu`, sau un `SubMenu` pe care îl arată și bara, ca cele două să fie o singură listă:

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

Un [InputLine](input-line.md) are propriile *Taie*, *Copiază*, *Lipește*, *Golește* și *Selectează tot*.

## În Python

Orice alt widget adaugă mixinul `ContextMenuHost` și are un copil `ContextMenu`:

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

Comanda aleasă rulează din gazdă, nu din ce avea tastatura, așa că îi răspund handlerele `on_*` și `commands:` ale gazdei.

## Hook-urile

O gazdă le poate suprascrie; fiecare are o valoare implicită.

| Metodă | Implicit | Ce este |
|---|---|---|
| `context_menu()` | primul copil `ContextMenu` vizibil | Meniul de arătat acum, sau None pentru niciunul. Suprascrieți-o pentru a construi unul care depinde de ce se află sub cursorul mouse-ului. |
| `prepare_context(x, y)` | nimic | Mută cursorul propriu al gazdei la un clic, înainte să se deschidă caseta. |
| `context_point()` | sub cursorul de text, altfel `(1, 1)` | Unde deschide tastatura caseta. |
| `context_focus` | `True` | Dacă deschiderea meniului îi dă gazdei tastatura. |

O gazdă care dă butonului drept altă semnificație întoarce None din `context_menu()` pentru un clic.

Alt cod adaugă intrări la fiecare gazdă a unei clase cu `contribute(HostClass, add)`, unde `add(host, menu)` le adaugă; ele sunt scoase din nou când caseta se închide, iar `withdraw()` retrage contribuția.

## Taste

| Tastă | Ce face |
|---|---|
| Clic dreapta | Pregătește la cursorul mouse-ului, apoi deschide meniul acolo |
| Menu, Shift+F10 | Comanda `ShowContextMenu`: îl deschide la `context_point()` |

În casetă, tastele sunt ale unui [PopupMenu](popup-menu.md), iar butonul drept alege și el.

## Vedeți și

- [`ContextMenu` în referința bibliotecii](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu), [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [Ferestre și meniuri](../10-windows-and-menus.md)
