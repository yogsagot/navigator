<!-- source: 4d80a046ef86 -->
# WindowList

Una lista cuyas filas son ventanas: el `TWindowList` de DOS Navigator, la lista que hay dentro del [Administrador de ventanas](window-manager-dialog.md). Cada fila es el número de la ventana y su `list_name()`; el cursor está en la ventana sobre la que actuar, así que no hay que mantener sincronizada ninguna lista paralela.

![Una lista de tres ventanas en un cuadro de diálogo, cada una con su número](../../en/widgets/shots/window-list.svg)

## En el marcado

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.window_list import WindowList

#: Pick one of the open windows.
PickWindowDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Go to window"

    WindowList:
        id: windows
        x: 2
        y: 2
        height: 5
        anchors:
            right: 2
        on_chosen: root.close(event.node)
```

La lista se rellena desde Python: `dialog.windows.show(desktop.windows())`.

## En Python

<!-- shot: 46x14 -->
```python
from navml.widgets import Desktop, Window
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.window_list import WindowList


def example() -> Dialog:
    desktop = Desktop(width=80, height=23)
    for title in ("Notes", "Log", "Bookmarks"):
        desktop.open(Window(title=title, width=30, height=8))
    dialog = Dialog(title="Go to window", modal_width=40, modal_height=12)
    windows = WindowList(parent=dialog, x=2, y=2, width=36, height=5)
    windows.show(list(reversed(desktop.windows())))   # top first
    return dialog
```

`show(windows)` las lista, pidiendo una sola vez a cada ventana nueva su `list_name()`; una ventana cuyo nombre está vacío se deja fuera. `selected` es la ventana bajo el cursor.

## Propiedades

`WindowList` es un [ListViewer](list-viewer.md); sus `items` son las ventanas.

| Propiedad | Predeterminado | Qué es |
|---|---|---|
| `items` | `[]` | Las ventanas listadas; se asignan con `show()`. |
| `cursor` | `0` | La fila en la que está el cursor. |
| `selected` | | La ventana bajo el cursor, o None. |

## Eventos y teclas

| Tecla | Qué hace |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Mueven el cursor |
| Enter, un doble clic | Emiten `ChosenEvent`, con la ventana como `node` |
| 1 .. 9 | Eligen directamente la ventana de ese número |

## Véase también

- [`WindowList` en la referencia de la biblioteca](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [Ventanas y menús](../10-windows-and-menus.md)
