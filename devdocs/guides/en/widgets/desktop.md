# Desktop

The layer windows live on: Turbo Vision's `TDeskTop`, without its background. It keeps the windows' order (the top
one has the keyboard), numbers them 1 to 9, and runs the window commands: zoom, next, close, tile, cascade, the list.
A desktop paints nothing itself, so whatever is behind it shows between the windows; here that is DOS Navigator's
desktop pattern.

![Two overlapping windows on a desktop, the second one on top and active](shots/desktop.svg)

## In markup

Windows declared as a desktop's children are on it from the start, numbered in order; the last is on top. Their
rectangles are state the user changes, so they are given with `=`, never bound.

```nml
from navml.widgets.desktop import Desktop
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: Two windows to start with.
Workspace(Desktop):
    Window:
        id: folders
        title: "Folders"
        x = 2
        y = 1
        width = 26
        height = 9

        ListViewer:
            items: ["bin", "docs", "src", "tests"]
            framed: False
            anchors:
                fill: 1

    Window:
        id: notes
        title: "Notes"
        x = 18
        y = 4
        width = 34
        height = 10

        ListViewer:
            items: ["Release on Friday", "Answer the mail", "Back up /srv"]
            framed: False
            anchors:
                fill: 1
```

Place the desktop where the windows may go, usually filling the band between a menu bar and a key bar; its size is
bound by whoever places it, and every window is pulled back onto it when it shrinks.

## In Python

`open()` adds a window on top, numbers it and gives it the keyboard:

<!-- shot: 56x16 -->
```python
from navml.widgets.desktop import Desktop
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window


def example() -> Desktop:
    desktop = Desktop(width=56, height=16)
    for title, x, y, items in (("Folders", 2, 1, ["bin", "docs", "src", "tests"]),
                               ("Notes", 18, 4, ["Release on Friday", "Answer the mail", "Back up /srv"])):
        window = Window(title=title, x=x, y=y, width=34 if title == "Notes" else 26, height=10)
        lines = ListViewer(parent=window, items=items, framed=False)
        lines.pin_edges(left=1, top=1, right=1, bottom=1)
        desktop.open(window)
    return desktop
```

Then, with the application running:

```python
from navml.widgets.desktop import Desktop
from navml.widgets.window import Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
log = desktop.open(Window(title="Log", x=10, y=4, width=30, height=10))
desktop.active_window          # log: the last opened is on top
desktop.activate(notes)        # bring it forward, with the control that had its keyboard
desktop.window_numbered(1)     # notes: Win+1, or Alt+Shift+F1
desktop.tile()                 # Window > Tile; also cascade() and close_all()
```

## Properties and methods

| Name | What it is |
|---|---|
| `active_window` | The top window, which has the keyboard; `None` on an empty desktop. Reactive. |
| `open_windows` | The windows in the order they came, a tuple replaced when one opens or closes. Reactive: bind to it to list them. |
| `open(window)` | Put a window on top, number it and give it the keyboard. |
| `activate(window)` | Raise a window and give it back the control that last had its keyboard. |
| `close_window(window)` | Take a window off; the next one is activated and the numbers close up. |
| `windows()` | The windows, bottom to top. |
| `window_numbered(n)` | The window numbered *n*, if any. |
| `next_window()`, `previous_window()` | Activate the next or previous window. |
| `tile()`, `cascade()`, `close_all()` | DOS Navigator's Window > Tile, Cascade and Close all. |

## Events and keys

| Event | When |
|---|---|
| `OpenedEvent` | A window was opened while the application runs. |
| `EmptiedEvent` | The last window was closed. |

| Key | What it does |
|---|---|
| Ctrl+F5 | Size or move the active window |
| Alt+Z | Zoom the active window |
| F9, Shift+F9 | The next or previous window |
| Ctrl+F4 | Close the active window |
| Alt+0, Win+0 | The list of windows |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | The window of that number |

The keys reach the desktop after the active window's own children, so a window may take one for itself.

## See also

- [`Desktop` in the reference](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md),
  [WindowManagerDialog](window-manager-dialog.md)
- [Windows and menus](../10-windows-and-menus.md)
