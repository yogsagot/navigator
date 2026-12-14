<!-- source: 4d80a046ef86 -->
# WindowList

Un elenco le cui righe sono finestre: il `TWindowList` di DOS Navigator, l'elenco dentro la
[Gestione finestre](window-manager-dialog.md). Ogni riga è il numero della finestra e il suo `list_name()`; il cursore
sta sulla finestra su cui agire, quindi non si tiene al passo nessun elenco parallelo.

![Un elenco di tre finestre in una finestra di dialogo, ciascuna con il suo numero](../../en/widgets/shots/window-list.svg)

## Nel markup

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

L'elenco viene riempito da Python: `dialog.windows.show(desktop.windows())`.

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

`show(windows)` le elenca, chiedendo una volta a ogni nuova finestra il suo `list_name()`; una finestra il cui nome è
vuoto viene esclusa. `selected` è la finestra sotto il cursore.

## Proprietà

`WindowList` è un [ListViewer](list-viewer.md); i suoi `items` sono le finestre.

| Proprietà | Predefinito | Che cos'è |
|---|---|---|
| `items` | `[]` | Le finestre elencate; impostate attraverso `show()`. |
| `cursor` | `0` | La riga su cui si trova il cursore. |
| `selected` | | La finestra sotto il cursore, oppure None. |

## Eventi e tasti

| Tasto | Cosa fa |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Spostano il cursore |
| Enter, un doppio clic | Emettono `ChosenEvent`, il cui `node` è la finestra |
| 1 .. 9 | Scelgono subito la finestra con quel numero |

## Vedi anche

- [`WindowList` nel riferimento della libreria](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [Finestre e menu](../10-windows-and-menus.md)
