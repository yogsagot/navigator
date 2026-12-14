<!-- source: 4d80a046ef86 -->
# WindowList

Список, строки которого — окна: `TWindowList` из DOS Navigator, список внутри
[Менеджера окон](window-manager-dialog.md). Каждая строка — номер окна и его `list_name()`; курсор стоит на окне, с
которым нужно что-то сделать, так что никакой параллельный список синхронно не поддерживается.

![Список из трёх окон в диалоге, у каждого свой номер](../../en/widgets/shots/window-list.svg)

## В разметке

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

Список заполняется из Python: `dialog.windows.show(desktop.windows())`.

## На Python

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

`show(windows)` выводит окна в список, спрашивая каждое новое окно о его `list_name()` один раз; окно с пустым именем
пропускается. `selected` — окно под курсором.

## Свойства

`WindowList` — это [ListViewer](list-viewer.md); его `items` — окна.

| Свойство | По умолчанию | Что это |
|---|---|---|
| `items` | `[]` | Окна в списке; задаются через `show()`. |
| `cursor` | `0` | Строка, на которой стоит курсор. |
| `selected` | | Окно под курсором или None. |

## События и клавиши

| Клавиша | Что делает |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Перемещают курсор |
| Enter, двойной щелчок | Выпустить `ChosenEvent`, его `node` — окно |
| 1 .. 9 | Сразу выбрать окно с этим номером |

## См. также

- [`WindowList` в справочнике по библиотеке](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [Окна и меню](../10-windows-and-menus.md)
