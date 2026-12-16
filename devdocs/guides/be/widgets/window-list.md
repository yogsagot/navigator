<!-- source: 4d80a046ef86 -->
# WindowList

Спіс, радкі якога — вокны: `TWindowList` з DOS Navigator, спіс унутры
[Кіраўніка вокнаў](window-manager-dialog.md). Кожны радок — нумар акна і яго `list_name()`; курсор стаіць на акне,
з якім трэба нешта зрабіць, таму ніякі паралельны спіс сінхранізаваць не трэба.

![Спіс з трох вокнаў у дыялогу, кожнае са сваім нумарам](../../en/widgets/shots/window-list.svg)

## У разметцы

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

Спіс запаўняецца з Python: `dialog.windows.show(desktop.windows())`.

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

`show(windows)` выводзіць іх у спіс, пытаючыся ў кожнага новага акна яго `list_name()` адзін раз; акно з пустым імем
не ўключаецца. `selected` — акно пад курсорам.

## Уласцівасці

`WindowList` — гэта [ListViewer](list-viewer.md); яго `items` — вокны.

| Уласцівасць | Па змаўчанні | Што гэта |
|---|---|---|
| `items` | `[]` | Вокны ў спісе; задаюцца праз `show()`. |
| `cursor` | `0` | Радок, на якім стаіць курсор. |
| `selected` | | Акно пад курсорам або None. |

## Падзеі і клавішы

| Клавіша | Што яна робіць |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Перамясціць курсор |
| Enter, падвойная пстрычка | Адправіць `ChosenEvent`, у якой `node` — гэта акно |
| 1 .. 9 | Адразу выбраць акно з гэтым нумарам |

## Глядзіце таксама

- [`WindowList` у даведніку па бібліятэцы](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [Вокны і меню](../10-windows-and-menus.md)
