# Window

A framed window on a [Desktop](desktop.md) that the user can drag, resize, zoom and close: Turbo Vision's
`TWindow`. Windows overlap; the top one is active and has the keyboard.

![A window titled "Bookmarks" holding a list](shots/window.svg)

## In markup

```nml
from navml.commands import CloseWindow
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: A list of bookmarks, in a window of its own.
BookmarkWindow(Window):
    title: "Bookmarks"
    help_topic: "bookmarks.md"
    x = 10
    y = 3
    width = 40
    height = 12
    min_width: 24
    first_focus: list

    keys:
        escape: CloseWindow

    ListViewer:
        id: list
        framed: False
        anchors:
            fill: 1
```

The rectangle is state: a drag, a resize and a zoom assign `x`, `y`, `width` and `height`, so give them starting
values with `=`, never a binding.

## In Python

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window


def example() -> Window:
    window = Window(title="Bookmarks", x=5, y=1, width=40, height=10, min_width=24)
    places = ListViewer(parent=window, framed=False)
    places.pin_edges(left=1, right=1, top=1, bottom=1)   # markup's `anchors: fill: 1`
    places.items = ["/home/user", "/etc", "/var/log", "/srv/backup", "/tmp"]
    window.first_focus = places
    return window
```

A window is shown by opening it on a desktop, which numbers it, puts it on top and gives it the keyboard:

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## Properties

| Property | Default | What it is |
|---|---|---|
| `title` | `""` | Shown centred on the top edge. |
| `number` | `0` | Its place in Win+1 .. Win+9 and the window strip; the desktop gives it. |
| `closable` | `True` | Whether the `[■]` icon is painted and closes it. |
| `zoomable` | `True` | Whether the `[↑]` icon is painted and a double click on the title zooms. |
| `resizable` | `True` | Whether the bottom-right corner is a grip. |
| `tileable` | `True` | Whether Window > Tile and Cascade arrange it. |
| `min_width`, `min_height` | `16`, `6` | The smallest a resize may make it. |
| `zoomed` | `False` | Filling the whole desktop; toggled by `toggle_zoom()`, never bound. |
| `first_focus` | `None` | The control the keyboard goes to whenever it becomes active. |
| `local_menu` | `None` | The menu a right click or Shift+F10 opens over it; see [ContextMenu](context-menu.md). |
| `help_topic` | `""` | What F1 shows while it is active. |

A window with something to lose answers `True` from `must_ask()` and asks in `ask_to_close()`; the close icon,
Ctrl+F4, Close all and quitting go through them.

## Keys

The desktop's keys act on the active window:

| Key | What it does |
|---|---|
| Ctrl+F5 | Size and move: arrows move, Shift+arrows size, Enter keeps, Esc undoes |
| Alt+Z | Zoom, or go back |
| F9, Shift+F9 | The next or previous window |
| Ctrl+F4 | Close |
| Alt+0 | The window list ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | The window of that number |

A drag on the title moves it, a drag on the grip resizes it, a click on `[■]` closes it.

## See also

- [`Window` in the reference](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Windows and menus](../10-windows-and-menus.md)
