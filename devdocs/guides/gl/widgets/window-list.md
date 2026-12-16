<!-- source: 4d80a046ef86 -->
# WindowList

Unha lista cuxas filas son xanelas: o `TWindowList` de DOS Navigator, a lista de dentro do
[Xestor de xanelas](window-manager-dialog.md). Cada fila é o número da xanela e o seu `list_name()`; o cursor está na
xanela sobre a que actuar, así que non se mantén ningunha lista paralela ao par.

![Unha lista de tres xanelas nunha caixa de diálogo, cada unha co seu número](../../en/widgets/shots/window-list.svg)

## En marcado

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

A lista énchese desde Python: `dialog.windows.show(desktop.windows())`.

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

`show(windows)` lístaas, pedíndolle unha vez a cada xanela nova o seu `list_name()`; unha xanela cuxo nome está
baleiro queda fóra. `selected` é a xanela baixo o cursor.

## Propiedades

`WindowList` é un [ListViewer](list-viewer.md); os seus `items` son as xanelas.

| Propiedade | Por defecto | Que é |
|---|---|---|
| `items` | `[]` | As xanelas listadas; asígnanse con `show()`. |
| `cursor` | `0` | A fila na que está o cursor. |
| `selected` | | A xanela baixo o cursor, ou None. |

## Eventos e teclas

| Tecla | Que fai |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Moven o cursor |
| Enter, un dobre clic | Emite `ChosenEvent`, co seu `node` a xanela |
| 1 .. 9 | Escolle directamente a xanela dese número |

## Vexa tamén

- [`WindowList` na referencia da biblioteca](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [Xanelas e menús](../10-windows-and-menus.md)
