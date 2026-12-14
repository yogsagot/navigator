<!-- source: 4d80a046ef86 -->
# WindowList

Список, рядки якого — вікна: `TWindowList` з DOS Navigator, список усередині [Менеджера вікон](window-manager-dialog.md). Кожен рядок — це номер вікна і його `list_name()`; курсор стоїть на вікні, з яким треба щось зробити, тож паралельний список синхронізувати не потрібно.

![Список із трьох вікон у діалозі, кожне зі своїм номером](../../en/widgets/shots/window-list.svg)

## У розмітці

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

Список заповнюється з Python: `dialog.windows.show(desktop.windows())`.

## У Python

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

`show(windows)` показує їх у списку, запитуючи кожне нове вікно про його `list_name()` один раз; вікно з порожньою назвою пропускається. `selected` — вікно під курсором.

## Властивості

`WindowList` — це [ListViewer](list-viewer.md); його `items` — вікна.

| Властивість | Типово | Що це |
|---|---|---|
| `items` | `[]` | Вікна в списку; задаються через `show()`. |
| `cursor` | `0` | Рядок, на якому курсор. |
| `selected` | | Вікно під курсором або None. |

## Події та клавіші

| Клавіша | Що робить |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Переміщують курсор |
| Enter, подвійне клацання | Надіслати `ChosenEvent`, його `node` — вікно |
| 1 .. 9 | Одразу вибрати вікно з цим номером |

## Див. також

- [`WindowList` у довіднику бібліотеки](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [Вікна та меню](../10-windows-and-menus.md)
