<!-- source: 4d80a046ef86 -->
# WindowList

Saraksts, kura rindas ir logi: DOS Navigator `TWindowList`, saraksts
[Logu pārvaldniekā](window-manager-dialog.md). Katra rinda ir loga numurs un tā `list_name()`; kursors ir uz loga, ar
kuru darboties, tāpēc nekāds paralēls saraksts nav jāuztur saskaņā.

![Triju logu saraksts dialogā, katram savs numurs](../../en/widgets/shots/window-list.svg)

## Iezīmēšanā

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

Sarakstu aizpilda no Python: `dialog.windows.show(desktop.windows())`.

## Python kodā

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

`show(windows)` tos uzskaita, katram jaunam logam vienreiz pajautājot tā `list_name()`; logs ar tukšu nosaukumu tiek
izlaists. `selected` ir logs zem kursora.

## Īpašības

`WindowList` ir [ListViewer](list-viewer.md); tā `items` ir logi.

| Īpašība | Noklusējums | Kas tā ir |
|---|---|---|
| `items` | `[]` | Uzskaitītie logi; iestata ar `show()`. |
| `cursor` | `0` | Rinda, uz kuras ir kursors. |
| `selected` | | Logs zem kursora vai None. |

## Notikumi un taustiņi

| Taustiņš | Ko tas dara |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Pārvieto kursoru |
| Enter, dubultklikšķis | Izsūta `ChosenEvent`, kura `node` ir logs |
| 1 .. 9 | Uzreiz izvēlas logu ar šo numuru |

## Skatīt arī

- [`WindowList` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [Logi un izvēlnes](../10-windows-and-menus.md)
