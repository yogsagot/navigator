<!-- source: 4d80a046ef86 -->
# WindowList

Saroksts, kura rindys ir lūgi: DOS Navigator `TWindowList`, saroksts dialogā [Lūgu puorvaldnīks](window-manager-dialog.md). Kotra rinda ir lūga numers i juo `list_name()`; kursors ir iz lūga, ar kū kaut kū dareit, tuopēc navajag turēt saskaņā nikaidu paralelu sarokstu.

![Treju lūgu saroksts dialogā, kotram ar sovu numeru](../../en/widgets/shots/window-list.svg)

## Īzeimēšonā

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

Sarokstu aizpylda nu Python: `dialog.windows.show(desktop.windows())`.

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

`show(windows)` jūs uzskaita, kotram jaunam lūgam vīnu reizi prasūt juo `list_name()`; lūgs ar tukšu vuordu teik izlaists. `selected` ir lūgs zam kursora.

## Eipašeibys

`WindowList` ir [ListViewer](list-viewer.md); juo `items` ir lūgi.

| Eipašeiba | Nūklusiejums | Kas tys ir |
|---|---|---|
| `items` | `[]` | Uzskaiteitī lūgi; īstotami caur `show()`. |
| `cursor` | `0` | Rinda, iz kurys ir kursors. |
| `selected` | | Lūgs zam kursora, voi None. |

## Nūtykumi i tausteni

| Tausteņs | Kū dora |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Puorvītoj kursoru |
| Enter, dubultklikšķs | Izsyuta `ChosenEvent`, kura `node` ir lūgs |
| 1 .. 9 | Uzreiz izavielēt lūgu ar itū numeru |

## Verīs ari

- [`WindowList` bibliotekys rūkysgruomotā](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [Lūgi i izvieļnis](../10-windows-and-menus.md)
