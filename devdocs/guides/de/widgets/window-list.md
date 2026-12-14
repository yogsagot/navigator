<!-- source: 4d80a046ef86 -->
# WindowList

Eine Liste, deren Zeilen Fenster sind: DOS Navigators `TWindowList`, die Liste in der
[Fensterverwaltung](window-manager-dialog.md). Jede Zeile ist die Nummer des Fensters und sein `list_name()`; der
Cursor steht auf dem Fenster, auf das gewirkt wird, sodass keine parallele Liste mitgeführt wird.

![Eine Liste von drei Fenstern in einem Dialog, jedes mit seiner Nummer](../../en/widgets/shots/window-list.svg)

## In Markup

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

Die Liste wird aus Python gefüllt: `dialog.windows.show(desktop.windows())`.

## In Python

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

`show(windows)` listet sie auf und fragt jedes neue Fenster einmal nach seinem `list_name()`; ein Fenster mit leerem
Namen wird ausgelassen. `selected` ist das Fenster unter dem Cursor.

## Eigenschaften

`WindowList` ist ein [ListViewer](list-viewer.md); seine `items` sind die Fenster.

| Eigenschaft | Standard | Bedeutung |
|---|---|---|
| `items` | `[]` | Die aufgelisteten Fenster; gesetzt über `show()`. |
| `cursor` | `0` | Die Zeile, auf der der Cursor steht. |
| `selected` | | Das Fenster unter dem Cursor, oder None. |

## Ereignisse und Tasten

| Taste | Wirkung |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Den Cursor bewegen |
| Enter, ein Doppelklick | `ChosenEvent` senden, sein `node` das Fenster |
| 1 .. 9 | Das Fenster mit dieser Nummer sofort wählen |

## Siehe auch

- [`WindowList` in der Bibliotheksreferenz](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [Fenster und Menüs](../10-windows-and-menus.md)
