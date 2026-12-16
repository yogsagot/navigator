<!-- source: 4d80a046ef86 -->
# WindowList

Setirleri penjireler bolan sanaw: DOS Navigator-yň `TWindowList`-i, [Penjireler dolandyryjysynyň](window-manager-dialog.md)
içindäki sanaw. Her setir penjiräniň belgisi we onuň `list_name()`-idir; kursor amal ediljek penjiräniň üstünde
durýar, şonuň üçin deňme-deň saklanýan parallel sanaw gerek däl.

![Dialog penjiresinde her biri öz belgisi bilen üç penjiräniň sanawy](../../en/widgets/shots/window-list.svg)

## Belgilemede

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

Sanaw Python-dan doldurylýar: `dialog.windows.show(desktop.windows())`.

## Python-da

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

`show(windows)` olary sanawa salýar, her täze penjireden onuň `list_name()`-ini bir gezek soraýar; ady boş penjire
sanawa goşulmaýar. `selected` kursoryň astyndaky penjiredir.

## Häsiýetler

`WindowList` [ListViewer](list-viewer.md)-dyr; onuň `items`-i penjirelerdir.

| Häsiýet | Adaty baha | Näme |
|---|---|---|
| `items` | `[]` | Sanawdaky penjireler; `show()` arkaly berilýär. |
| `cursor` | `0` | Kursoryň duran setiri. |
| `selected` | | Kursoryň astyndaky penjire ýa-da None. |

## Wakalar we düwmeler

| Düwme | Näme edýär |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Kursory süýşürýär |
| Enter, iki gezek basmak | `ChosenEvent` iberýär, onuň `node`-y penjire |
| 1 .. 9 | Şol belgili penjiräni derrew saýlaýar |

## Şeýle hem serediň

- [`WindowList` kitaphana salgylanmasynda](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [Penjireler we menýular](../10-windows-and-menus.md)
