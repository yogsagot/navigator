<!-- source: 4d80a046ef86 -->
# WindowList

En lista vars rader är fönster: DOS Navigators `TWindowList`, listan i
[Fönsterhanterare](window-manager-dialog.md). Varje rad är fönstrets nummer och dess `list_name()`; markören står på
fönstret som ska hanteras, så ingen parallell lista behöver hållas i takt.

![En lista med tre fönster i en dialogruta, vart och ett med sitt nummer](../../en/widgets/shots/window-list.svg)

## I märkspråket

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

Listan fylls från Python: `dialog.windows.show(desktop.windows())`.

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

`show(windows)` listar dem och frågar varje nytt fönster efter dess `list_name()` en gång; ett fönster vars namn är tomt
utelämnas. `selected` är fönstret under markören.

## Egenskaper

`WindowList` är en [ListViewer](list-viewer.md); dess `items` är fönstren.

| Egenskap | Standard | Vad det är |
|---|---|---|
| `items` | `[]` | De listade fönstren; sätts genom `show()`. |
| `cursor` | `0` | Raden som markören står på. |
| `selected` | | Fönstret under markören, eller None. |

## Händelser och tangenter

| Tangent | Vad den gör |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Flytta markören |
| Enter, ett dubbelklick | Skicka `ChosenEvent`, med fönstret som `node` |
| 1 .. 9 | Välj fönstret med det numret direkt |

## Se även

- [`WindowList` i biblioteksreferensen](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [Fönster och menyer](../10-windows-and-menus.md)
