# WindowManagerDialog

Window > List (Alt+0): DOS Navigator's *Windows Manager*. It lists the windows of a [Desktop](desktop.md), top
first, in a [WindowList](window-list.md); OK answers with the window under the cursor, Close closes that window and
stays up while any are left.

![The Windows Manager listing three windows](shots/window-manager-dialog.svg)

The desktop opens it itself for the `WindowManager` command (Alt+0, Win+0) and brings forward the window chosen, so
an application usually needs nothing more than the key.

## In markup

A document derives from it to change what it says or which help page its Help button asks for; in the hand-written
half the list is `windows` and the buttons `pick`, `shut`, `abandon` and `helper`:

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## In Python

<!-- shot: 74x17 -->
```python
from navml.widgets import Desktop, Window
from navml.widgets.window_manager import WindowManagerDialog


def example() -> WindowManagerDialog:
    desktop = Desktop(width=80, height=23)
    for title in ("Notes", "Log", "Bookmarks"):
        desktop.open(Window(title=title, width=30, height=8))
    return WindowManagerDialog(desktop)
```

Run it as any dialog, from a task the handler starts, never awaited inside the handler:

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## Properties

| Name | What it is |
|---|---|
| `desktop` | The desktop whose windows are listed; the constructor's argument. |
| `windows` | The [WindowList](window-list.md). |
| `refresh()` | List the desktop's visible windows again, top first. |
| `accept()` | The window under the cursor: the dialog's answer. |
| `close_selected()` | Close the window under the cursor, asking first if it must. |

It is a 70 by 14 [Dialog](dialog.md), every rectangle the original's. Close is greyed while the window under the
cursor is not `closable`, and the dialog closes when the last window does.

## Keys

| Key | What it does |
|---|---|
| Enter, Alt+K | Answer with the window under the cursor |
| Alt+L | Close that window |
| 1 .. 9 | Answer with the window of that number |
| Esc | Cancel |
| Alt+H | Help: the application's `Help` command |

## See also

- [`WindowManagerDialog` in the reference](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [Windows and menus](../10-windows-and-menus.md)
