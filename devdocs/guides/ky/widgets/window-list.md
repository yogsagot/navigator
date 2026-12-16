<!-- source: 4d80a046ef86 -->
# WindowList

Саптары терезелер болгон тизме: DOS Navigator'дун `TWindowList` классы, [Терезелер башкаргычынын](window-manager-dialog.md) ичиндеги тизме. Ар бир сап — терезенин номери жана анын `list_name()` мааниси; курсор аракет кылына турган терезеде турат, ошондуктан аны менен шайкеш кармалуучу параллель тизме жок.

![Диалогдогу үч терезенин тизмеси, ар биринин номери менен](../../en/widgets/shots/window-list.svg)

## Белгилөөдө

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

Тизме Python'дон толтурулат: `dialog.windows.show(desktop.windows())`.

## Python'до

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

`show(windows)` аларды тизмелейт, ар бир жаңы терезеден анын `list_name()` маанисин бир жолу сурайт; аты бош терезе тизмеге кирбейт. `selected` — курсордун астындагы терезе.

## Касиеттер

`WindowList` — [ListViewer](list-viewer.md); анын `items` тизмеси терезелер.

| Касиет | Демейки | Эмне |
|---|---|---|
| `items` | `[]` | Тизмеленген терезелер; `show()` аркылуу берилет. |
| `cursor` | `0` | Курсор турган сап. |
| `selected` | | Курсордун астындагы терезе, же None. |

## Окуялар жана баскычтар

| Баскыч | Эмне кылат |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Курсорду жылдырат |
| Enter, кош чыкылдатуу | `ChosenEvent` окуясын жөнөтөт, анын `node` мааниси — терезе |
| 1 .. 9 | Ошол номердеги терезени дароо тандайт |

## Ошондой эле караңыз

- [`WindowList` китепкананын маалымдамасында](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [Терезелер жана менюлар](../10-windows-and-menus.md)
