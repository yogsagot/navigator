<!-- source: 4d80a046ef86 -->
# WindowList

En liste, hvis rækker er vinduer: DOS Navigators `TWindowList`, listen inde i
[Vindueshåndtering](window-manager-dialog.md). Hver række er vinduets nummer og dets `list_name()`; markøren står på
det vindue, der skal handles på, så ingen parallel liste skal holdes i takt.

![En liste over tre vinduer i en dialogboks, hvert med sit nummer](../../en/widgets/shots/window-list.svg)

## I markup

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

Listen udfyldes fra Python: `dialog.windows.show(desktop.windows())`.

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

`show(windows)` opregner dem og spørger hvert nyt vindue om dets `list_name()` én gang; et vindue, hvis navn er tomt,
udelades. `selected` er vinduet under markøren.

## Egenskaber

`WindowList` er en [ListViewer](list-viewer.md); dens `items` er vinduerne.

| Egenskab | Standard | Hvad den er |
|---|---|---|
| `items` | `[]` | De opregnede vinduer; sættes gennem `show()`. |
| `cursor` | `0` | Den række, markøren står på. |
| `selected` | | Vinduet under markøren, eller None. |

## Hændelser og taster

| Tast | Hvad den gør |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Flyt markøren |
| Enter, et dobbeltklik | Udsend `ChosenEvent` med vinduet som `node` |
| 1 .. 9 | Vælg vinduet med det nummer med det samme |

## Se også

- [`WindowList` i biblioteksreferencen](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [Vinduer og menuer](../10-windows-and-menus.md)
