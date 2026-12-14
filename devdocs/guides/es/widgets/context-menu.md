<!-- source: cb0792a55b81 -->
# ContextMenu

El menú propio de un widget, abierto donde el usuario lo señala: un clic derecho, la tecla Menu o Shift+F10. Una desviación: DOS Navigator y Turbo Vision no tenían ninguno. Son dos piezas: `ContextMenu`, un [SubMenu](menu-bar.md#submenu-menuitem-y-menuline) declarado como hijo del widget al que pertenece, que nunca se une a la barra de menús; y `ContextMenuHost`, el mixin (clase de mezcla) que lo abre en un [PopupMenu](popup-menu.md) y ejecuta desde el anfitrión el comando elegido.

![Una lista en una ventana con su menú contextual abierto sobre una fila](../../en/widgets/shots/context-menu.svg)

## En el marcado

Una [Window](window.md) no necesita ningún mixin: su `local_menu` es el menú que abre. Nombre allí un hijo `ContextMenu`, o un `SubMenu` que también muestre la barra, para que ambos sean una sola lista:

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

Una [InputLine](input-line.md) tiene los suyos propios: *Cortar*, *Copiar*, *Pegar*, *Borrar* y *Seleccionar todo*.

## En Python

Cualquier otro widget mezcla `ContextMenuHost` y contiene un hijo `ContextMenu`:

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

El comando elegido se ejecuta desde el anfitrión, no desde lo que tuviera el teclado, así que le responden los manejadores `on_*` y los `commands:` del anfitrión.

## Los hooks

Un anfitrión puede sobrescribir estos; cada uno tiene un valor predeterminado.

| Método | Predeterminado | Qué es |
|---|---|---|
| `context_menu()` | el primer hijo `ContextMenu` visible | El menú que se muestra ahora, o None para ninguno. Se sobrescribe para construir uno que dependa de lo que hay bajo el puntero. |
| `prepare_context(x, y)` | nada | Mueve el cursor propio del anfitrión a un clic, antes de que se abra el cuadro. |
| `context_point()` | bajo el cursor de texto, si no `(1, 1)` | Dónde abre el cuadro el teclado. |
| `context_focus` | `True` | Si abrir el menú da el teclado al anfitrión. |

Un anfitrión que da otro significado al botón derecho devuelve None desde `context_menu()` para un clic.

Otro código añade entradas a todos los anfitriones de una clase con `contribute(HostClass, add)`, donde `add(host, menu)` las añade; se retiran de nuevo al cerrarse el cuadro, y `withdraw()` deshace la contribución.

## Teclas

| Tecla | Qué hace |
|---|---|
| Clic derecho | Prepara en el puntero y luego abre allí el menú |
| Menu, Shift+F10 | El comando `ShowContextMenu`: lo abre en `context_point()` |

En el cuadro, las teclas son las de un [PopupMenu](popup-menu.md), y el botón derecho también elige.

## Véase también

- [`ContextMenu` en la referencia de la biblioteca](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu), [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [Ventanas y menús](../10-windows-and-menus.md)
