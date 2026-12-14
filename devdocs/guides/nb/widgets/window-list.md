<!-- source: 4d80a046ef86 -->
# WindowList

En liste der radene er vinduer: DOS Navigators `TWindowList`, listen inne i dialogboksen [Vindusbehandler](window-manager-dialog.md). Hver rad er vinduets nummer og dets `list_name()`; markøren står på vinduet som skal behandles, så ingen parallell liste må holdes i takt.

![En liste med tre vinduer i en dialogboks, hvert med sitt nummer](../../en/widgets/shots/window-list.svg)

## I markering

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

Listen fylles fra Python: `dialog.windows.show(desktop.windows())`.

## I Python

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

`show(windows)` lister dem og spør hvert nye vindu om dets `list_name()` én gang; et vindu med tomt navn utelates. `selected` er vinduet under markøren.

## Egenskaper

`WindowList` er en [ListViewer](list-viewer.md); dens `items` er vinduene.

| Egenskap | Standard | Hva den er |
|---|---|---|
| `items` | `[]` | Vinduene som listes; settes gjennom `show()`. |
| `cursor` | `0` | Raden markøren står på. |
| `selected` | | Vinduet under markøren, eller None. |

## Hendelser og taster

| Tast | Hva den gjør |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Flytter markøren |
| Enter, et dobbeltklikk | Sender `ChosenEvent`, med vinduet som `node` |
| 1 .. 9 | Velger vinduet med det nummeret direkte |

## Se også

- [`WindowList` i bibliotekreferansen](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [Vinduer og menyer](../10-windows-and-menus.md)
