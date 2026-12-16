<!-- source: cb0792a55b81 -->
# ContextMenu

O menú propio dun widget, aberto onde o usuario o sinala: un clic co botón dereito, a tecla Menu ou Shift+F10. Un
afastamento do orixinal: DOS Navigator e Turbo Vision non tiñan ningún. Dúas pezas: `ContextMenu`, un
[SubMenu](menu-bar.md#submenu-menuitem-e-menuline) declarado como fillo do widget ao que pertence, que nunca se une
á barra de menú; e `ContextMenuHost`, o mixin que o abre nun [PopupMenu](popup-menu.md) e executa desde o anfitrión a
orde escollida.

![Unha lista nunha xanela co seu menú contextual aberto sobre unha fila](../../en/widgets/shots/context-menu.svg)

## En marcado

Unha [Window](window.md) non precisa ningún mixin: o seu `local_menu` é o menú que abre. Nomee alí un fillo
`ContextMenu`, ou un `SubMenu` que tamén mostra a barra, para que os dous sexan unha mesma lista:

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

Unha [InputLine](input-line.md) ten os seus propios *Cortar*, *Copiar*, *Pegar*, *Limpar* e *Seleccionar todo*.

## En Python

Calquera outro widget mestura `ContextMenuHost` e ten un fillo `ContextMenu`:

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

A orde escollida execútase desde o anfitrión, non desde o que tivese o teclado, así que lle responden os manexadores
`on_*` e os `commands:` do anfitrión.

## Os hooks

Un anfitrión pode sobrescribir estes; cada un ten un valor por defecto.

| Método | Por defecto | Que é |
|---|---|---|
| `context_menu()` | o primeiro fillo `ContextMenu` visible | O menú que mostrar agora, ou None para ningún. Sobrescríbao para construír un que dependa do que hai baixo o punteiro. |
| `prepare_context(x, y)` | nada | Move o cursor propio do anfitrión ao lugar do clic, antes de que se abra a caixa. |
| `context_point()` | baixo o cursor de texto, se non `(1, 1)` | Onde abre a caixa o teclado. |
| `context_focus` | `True` | Se abrir o menú lle dá o teclado ao anfitrión. |

Un anfitrión que lle dá outro significado ao botón dereito devolve None desde `context_menu()` para un clic.

Outro código engade entradas a todos os anfitrións dunha clase con `contribute(HostClass, add)`, onde `add(host, menu)`
as engade; quítanse de novo cando se pecha a caixa, e `withdraw()` retira a achega.

## Teclas

| Tecla | Que fai |
|---|---|
| Clic co botón dereito | Prepara no punteiro e abre alí o menú |
| Menu, Shift+F10 | A orde `ShowContextMenu`: ábreo en `context_point()` |

Na caixa, as teclas son as dun [PopupMenu](popup-menu.md), e o botón dereito tamén escolle.

## Vexa tamén

- [`ContextMenu` na referencia da biblioteca](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu),
  [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [Xanelas e menús](../10-windows-and-menus.md)
