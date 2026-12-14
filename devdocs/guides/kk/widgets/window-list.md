<!-- source: 4d80a046ef86 -->
# WindowList

Жолдары терезелер болып табылатын тізім: DOS Navigator-дың `TWindowList`-і,
[Терезелер басқарушысы](window-manager-dialog.md) ішіндегі тізім. Әр жол -- терезенің нөмірі және оның `list_name()`-і;
меңзер әрекет етілетін терезеде тұрады, сондықтан онымен қатар жүретін параллель тізім ұсталмайды.

![Диалог терезесіндегі үш терезенің тізімі, әрқайсысы өз нөмірімен](../../en/widgets/shots/window-list.svg)

## Белгілеуде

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

Тізім Python-нан толтырылады: `dialog.windows.show(desktop.windows())`.

## Python-да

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

`show(windows)` оларды тізеді, әр жаңа терезеден оның `list_name()`-ін бір рет сұрайды; аты бос терезе тізімге
енбейді. `selected` -- меңзердің астындағы терезе.

## Қасиеттер

`WindowList` -- [ListViewer](list-viewer.md); оның `items`-і -- терезелер.

| Қасиет | Әдепкі | Бұл не |
|---|---|---|
| `items` | `[]` | Тізімдегі терезелер; `show()` арқылы орнатылады. |
| `cursor` | `0` | Меңзер тұрған жол. |
| `selected` | | Меңзердің астындағы терезе, немесе None. |

## Оқиғалар мен пернелер

| Перне | Не істейді |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Меңзерді жылжытады |
| Enter, қос шерту | `ChosenEvent` жібереді, оның `node`-ы -- терезе |
| 1 .. 9 | Сол нөмірлі терезені бірден таңдайды |

## Сондай-ақ қараңыз

- [`WindowList` кітапхана анықтамалығында](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [Терезелер мен мәзірлер](../10-windows-and-menus.md)
