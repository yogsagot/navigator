# WindowList

A list whose rows are windows: DOS Navigator's `TWindowList`, the list inside the
[Windows Manager](window-manager-dialog.md). Each row is the window's number and its `list_name()`; the cursor is on
the window to act on, so no parallel list is kept in step.

![A list of three windows in a dialog, each with its number](shots/window-list.svg)

## In markup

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

The list is filled from Python: `dialog.windows.show(desktop.windows())`.

## In Python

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

`show(windows)` lists them, asking each new window for its `list_name()` once; a window whose name is empty is left
out. `selected` is the window under the cursor.

## Properties

`WindowList` is a [ListViewer](list-viewer.md); its `items` are the windows.

| Property | Default | What it is |
|---|---|---|
| `items` | `[]` | The windows listed; set through `show()`. |
| `cursor` | `0` | The row the cursor is on. |
| `selected` | | The window under the cursor, or None. |

## Events and keys

| Key | What it does |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Move the cursor |
| Enter, a double click | Emit `ChosenEvent`, its `node` the window |
| 1 .. 9 | Choose the window of that number outright |

## See also

- [`WindowList` in the reference](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [Windows and menus](../10-windows-and-menus.md)
