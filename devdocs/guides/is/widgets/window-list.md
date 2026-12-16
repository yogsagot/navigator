<!-- source: 4d80a046ef86 -->
# WindowList

Listi þar sem línurnar eru gluggar: `TWindowList` úr DOS Navigator, listinn inni í
[Gluggastjóra](window-manager-dialog.md). Hver lína er númer gluggans og `list_name()` hans; bendillinn er á
glugganum sem á að vinna með, svo að enginn samhliða listi er haldinn í takt.

![Listi yfir þrjá glugga í svarglugga, hver með sitt númer](../../en/widgets/shots/window-list.svg)

## Í ívafi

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

Listinn er fylltur úr Python: `dialog.windows.show(desktop.windows())`.

## Í Python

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

`show(windows)` birtir þá og spyr hvern nýjan glugga einu sinni um `list_name()` hans; gluggi með tómt nafn er
skilinn út undan. `selected` er glugginn undir bendlinum.

## Eiginleikar

`WindowList` er [ListViewer](list-viewer.md); `items` hans eru gluggarnir.

| Eiginleiki | Sjálfgefið | Hvað hann er |
|---|---|---|
| `items` | `[]` | Gluggarnir á listanum; stillt með `show()`. |
| `cursor` | `0` | Línan sem bendillinn er á. |
| `selected` | | Glugginn undir bendlinum, eða None. |

## Atburðir og lyklar

| Lykill | Hvað hann gerir |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Færa bendilinn |
| Enter, tvísmellur | Senda `ChosenEvent`, með gluggann sem `node` |
| 1 .. 9 | Velja gluggann með því númeri strax |

## Sjá einnig

- [`WindowList` í uppflettiriti forritasafns](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [Gluggar og valmyndir](../10-windows-and-menus.md)
