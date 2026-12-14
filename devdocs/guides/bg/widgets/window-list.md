<!-- source: 4d80a046ef86 -->
# WindowList

Списък, чиито редове са прозорци: `TWindowList` на DOS Navigator, списъкът в диалоговия прозорец
[Диспечер на прозорци](window-manager-dialog.md). Всеки ред е номерът на прозореца и неговото `list_name()`; курсорът е
на прозореца, върху който да се действа, така че не се поддържа успореден списък.

![Списък от три прозореца в диалогов прозорец, всеки със своя номер](../../en/widgets/shots/window-list.svg)

## В маркирането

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

Списъкът се попълва от Python: `dialog.windows.show(desktop.windows())`.

## В Python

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

`show(windows)` ги изрежда, като пита всеки нов прозорец за неговото `list_name()` веднъж; прозорец с празно име се
пропуска. `selected` е прозорецът под курсора.

## Свойства

`WindowList` е [ListViewer](list-viewer.md); неговите `items` са прозорците.

| Свойство | По подразбиране | Какво е |
|---|---|---|
| `items` | `[]` | Изредените прозорци; задават се чрез `show()`. |
| `cursor` | `0` | Редът, на който е курсорът. |
| `selected` | | Прозорецът под курсора или None. |

## Събития и клавиши

| Клавиш | Какво прави |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Местят курсора |
| Enter, двойно щракване | Изпраща `ChosenEvent`, чийто `node` е прозорецът |
| 1 .. 9 | Избира направо прозореца с този номер |

## Вижте също

- [`WindowList` в справочника на библиотеката](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [Прозорци и менюта](../10-windows-and-menus.md)
