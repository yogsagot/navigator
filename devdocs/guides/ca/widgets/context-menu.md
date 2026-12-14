<!-- source: cb0792a55b81 -->
# ContextMenu

El menú propi d'un giny, obert allà on l'usuari l'assenyala: un clic amb el botó dret, la tecla Menu o Shift+F10. Una
desviació: DOS Navigator i Turbo Vision no en tenien. Dues peces: `ContextMenu`, un
[SubMenu](menu-bar.md#submenu-menuitem-i-menuline) declarat com a fill del giny al qual pertany, que no entra mai a
la barra de menús; i `ContextMenuHost`, el mixin que l'obre en un [PopupMenu](popup-menu.md) i executa des de
l'amfitrió l'ordre triada.

![Una llista en una finestra amb el seu menú contextual obert damunt d'una fila](../../en/widgets/shots/context-menu.svg)

## En marcatge

Una [Window](window.md) no necessita cap mixin: el seu `local_menu` és el menú que obre. Hi podeu anomenar un fill
`ContextMenu`, o un `SubMenu` que també mostra la barra, de manera que tots dos siguin una sola llista:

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

Una [InputLine](input-line.md) té els seus propis *Retalla*, *Copia*, *Enganxa*, *Neteja* i *Selecciona-ho tot*.

## En Python

Qualsevol altre giny incorpora el mixin `ContextMenuHost` i té un fill `ContextMenu`:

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

L'ordre triada s'executa des de l'amfitrió, no des del que tingués el teclat, de manera que hi responen els gestors
`on_*` i les `commands:` de l'amfitrió.

## Els ganxos

Un amfitrió pot sobreescriure aquests mètodes; cadascun té un comportament per defecte.

| Mètode | Per defecte | Què és |
|---|---|---|
| `context_menu()` | el primer fill `ContextMenu` visible | El menú que cal mostrar ara, o None per a cap. Sobreescriviu-lo per construir-ne un que depengui del que hi ha sota el punter. |
| `prepare_context(x, y)` | res | Mou el cursor propi de l'amfitrió al lloc del clic, abans que s'obri el quadre. |
| `context_point()` | sota el cursor de text, si no `(1, 1)` | On l'obre el teclat. |
| `context_focus` | `True` | Si obrir el menú dona el teclat a l'amfitrió. |

Un amfitrió que dona un altre significat al botó dret retorna None des de `context_menu()` per a un clic.

Altre codi afegeix entrades a tots els amfitrions d'una classe amb `contribute(HostClass, add)`, on `add(host, menu)`
les afegeix; es tornen a treure quan es tanca el quadre, i `withdraw()` retira la contribució.

## Tecles

| Tecla | Què fa |
|---|---|
| Clic amb el botó dret | Prepara al punter i després hi obre el menú |
| Menu, Shift+F10 | L'ordre `ShowContextMenu`: l'obre a `context_point()` |

Dins del quadre, les tecles són les d'un [PopupMenu](popup-menu.md), i el botó dret també tria.

## Vegeu també

- [`ContextMenu` a la referència de la biblioteca](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu),
  [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [Finestres i menús](../10-windows-and-menus.md)
