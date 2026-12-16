<!-- source: 4d80a046ef86 -->
# WindowList

Листа чии редови се прозорци: `TWindowList` на DOS Navigator, листата во
[Управувачот со прозорци](window-manager-dialog.md). Секој ред е бројот на прозорецот и неговото `list_name()`;
курсорот е на прозорецот врз кој треба да се дејствува, па не се одржува паралелна листа во чекор.

![Листа од три прозорци во дијалог, секој со својот број](../../en/widgets/shots/window-list.svg)

## Во јазикот за означување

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

Листата се пополнува од Python: `dialog.windows.show(desktop.windows())`.

## Во Python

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

`show(windows)` ги наведува, барајќи го од секој нов прозорец неговото `list_name()` еднаш; прозорец со празно име се
изостава. `selected` е прозорецот под курсорот.

## Својства

`WindowList` е [ListViewer](list-viewer.md); неговите `items` се прозорците.

| Својство | Основно | Што е |
|---|---|---|
| `items` | `[]` | Наведените прозорци; се поставуваат преку `show()`. |
| `cursor` | `0` | Редот на кој е курсорот. |
| `selected` | | Прозорецот под курсорот, или None. |

## Настани и тастери

| Тастер | Што прави |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Го поместуваат курсорот |
| Enter, двоен клик | Емитува `ChosenEvent`, со прозорецот како негов `node` |
| 1 .. 9 | Веднаш го избира прозорецот со тој број |

## Видете исто така

- [`WindowList` во референцата за библиотеката](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [Прозорци и менија](../10-windows-and-menus.md)
