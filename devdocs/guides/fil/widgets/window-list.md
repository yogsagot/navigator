<!-- source: 4d80a046ef86 -->
# WindowList

Isang listahan na ang mga hilera ay mga window: ang `TWindowList` ng DOS Navigator, ang listahan sa loob ng [Tagapamahala ng Window](window-manager-dialog.md). Ang bawat hilera ay ang numero ng window at ang `list_name()` nito; nasa window na kikilusan ang cursor, kaya walang kahanay na listahang kailangang panatilihing kasabay.

![Isang listahan ng tatlong window sa isang dialog box, bawat isa ay may numero](../../en/widgets/shots/window-list.svg)

## Sa markup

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

Pinupunan ang listahan mula sa Python: `dialog.windows.show(desktop.windows())`.

## Sa Python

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

Inililista ng `show(windows)` ang mga ito, tinatanong ang bawat bagong window ng `list_name()` nito nang isang beses; iniiwan ang window na walang laman ang pangalan. Ang `selected` ay ang window sa ilalim ng cursor.

## Mga property

Ang `WindowList` ay isang [ListViewer](list-viewer.md); ang mga `items` nito ay ang mga window.

| Property | Default | Ano ito |
|---|---|---|
| `items` | `[]` | Ang mga nakalistang window; itinatakda sa pamamagitan ng `show()`. |
| `cursor` | `0` | Ang hilerang kinaroroonan ng cursor. |
| `selected` | | Ang window sa ilalim ng cursor, o None. |

## Mga event at key

| Key | Ginagawa nito |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Ilipat ang cursor |
| Enter, pag-double-click | I-emit ang `ChosenEvent`, ang `node` nito ay ang window |
| 1 .. 9 | Piliin agad ang window na may numerong iyon |

## Tingnan din

- [`WindowList` sa sanggunian ng library](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [Mga window at menu](../10-windows-and-menus.md)
