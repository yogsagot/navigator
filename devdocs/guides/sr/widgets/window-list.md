<!-- source: 4d80a046ef86 -->
# WindowList

Списак чији су редови прозори: `TWindowList` из DOS Navigator-а, списак унутар
[Управника прозора](window-manager-dialog.md). Сваки ред је број прозора и његов `list_name()`; курсор је на
прозору над којим се делује, па се никакав паралелни списак не одржава усклађеним.

![Списак три прозора у дијалогу, сваки са својим бројем](../../en/widgets/shots/window-list.svg)

## У означавању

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

Списак се попуњава из Python-а: `dialog.windows.show(desktop.windows())`.

## У Python-у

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

`show(windows)` их наводи, питајући сваки нови прозор за његов `list_name()` једном; прозор чије је име празно се
изоставља. `selected` је прозор под курсором.

## Својства

`WindowList` је [ListViewer](list-viewer.md); његове `items` су прозори.

| Својство | Подразумевано | Шта је |
|---|---|---|
| `items` | `[]` | Наведени прозори; постављају се кроз `show()`. |
| `cursor` | `0` | Ред на коме је курсор. |
| `selected` | | Прозор под курсором, или None. |

## Догађаји и тастери

| Тастер | Шта ради |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Померају курсор |
| Enter, двоклик | Емитује `ChosenEvent`, чији је `node` прозор |
| 1 .. 9 | Одмах бира прозор с тим бројем |

## Видети такође

- [`WindowList` у референтном приручнику библиотеке](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [Прозори и менији](../10-windows-and-menus.md)
