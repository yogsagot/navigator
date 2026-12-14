<!-- source: 4d80a046ef86 -->
# WindowList

O listă ale cărei rânduri sunt ferestre: `TWindowList` din DOS Navigator, lista din [Manager de ferestre](window-manager-dialog.md). Fiecare rând este numărul ferestrei și `list_name()`-ul ei; cursorul se află pe fereastra asupra căreia se acționează, așa că nu se ține în pas nicio listă paralelă.

![O listă de trei ferestre într-o casetă de dialog, fiecare cu numărul ei](../../en/widgets/shots/window-list.svg)

## În marcaj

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

Lista se completează din Python: `dialog.windows.show(desktop.windows())`.

## În Python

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

`show(windows)` le listează, cerând fiecărei ferestre noi `list_name()`-ul o singură dată; o fereastră cu numele gol este lăsată pe dinafară. `selected` este fereastra de sub cursor.

## Proprietăți

`WindowList` este un [ListViewer](list-viewer.md); `items` ale sale sunt ferestrele.

| Proprietate | Implicit | Ce este |
|---|---|---|
| `items` | `[]` | Ferestrele listate; setate prin `show()`. |
| `cursor` | `0` | Rândul pe care se află cursorul. |
| `selected` | | Fereastra de sub cursor, sau None. |

## Evenimente și taste

| Tastă | Ce face |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Mută cursorul |
| Enter, un dublu clic | Emite `ChosenEvent`, cu fereastra în `node` |
| 1 .. 9 | Alege direct fereastra cu acel număr |

## Vedeți și

- [`WindowList` în referința bibliotecii](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [Ferestre și meniuri](../10-windows-and-menus.md)
