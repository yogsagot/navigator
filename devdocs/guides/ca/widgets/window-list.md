<!-- source: 4d80a046ef86 -->
# WindowList

Una llista les files de la qual són finestres: el `TWindowList` de DOS Navigator, la llista de dins del
[Gestor de finestres](window-manager-dialog.md). Cada fila és el número de la finestra i el seu `list_name()`; el
cursor és a la finestra sobre la qual cal actuar, de manera que no cal mantenir al dia cap llista paral·lela.

![Una llista de tres finestres en un quadre de diàleg, cadascuna amb el seu número](../../en/widgets/shots/window-list.svg)

## En marcatge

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

La llista s'omple des de Python: `dialog.windows.show(desktop.windows())`.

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

`show(windows)` les llista, i demana una sola vegada a cada finestra nova el seu `list_name()`; una finestra amb el
nom buit queda fora. `selected` és la finestra que hi ha sota el cursor.

## Propietats

`WindowList` és un [ListViewer](list-viewer.md); els seus `items` són les finestres.

| Propietat | Per defecte | Què és |
|---|---|---|
| `items` | `[]` | Les finestres llistades; s'assignen amb `show()`. |
| `cursor` | `0` | La fila on és el cursor. |
| `selected` | | La finestra que hi ha sota el cursor, o None. |

## Esdeveniments i tecles

| Tecla | Què fa |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Mouen el cursor |
| Enter, un doble clic | Emeten `ChosenEvent`, amb la finestra com a `node` |
| 1 .. 9 | Trien directament la finestra d'aquest número |

## Vegeu també

- [`WindowList` a la referència de la biblioteca](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [Finestres i menús](../10-windows-and-menus.md)
