<!-- source: 4d80a046ef86 -->
# WindowList

Popis čiji su retci prozori: DOS Navigatorov `TWindowList`, popis unutar
[Upravitelja prozora](window-manager-dialog.md). Svaki redak je broj prozora i njegov `list_name()`; pokazivač je na
prozoru na kojem treba djelovati, pa se ne održava nikakav usporedni popis.

![Popis triju prozora u dijaloškom okviru, svaki sa svojim brojem](../../en/widgets/shots/window-list.svg)

## U označavanju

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

Popis se ispunjava iz Pythona: `dialog.windows.show(desktop.windows())`.

## U Pythonu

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

`show(windows)` ih navodi, pitajući svaki novi prozor jednom za njegov `list_name()`; prozor čiji je naziv prazan
izostavlja se. `selected` je prozor pod pokazivačem.

## Svojstva

`WindowList` je [ListViewer](list-viewer.md); njegovi `items` su prozori.

| Svojstvo | Zadano | Što je |
|---|---|---|
| `items` | `[]` | Navedeni prozori; postavljaju se kroz `show()`. |
| `cursor` | `0` | Redak na kojem je pokazivač. |
| `selected` | | Prozor pod pokazivačem, ili None. |

## Događaji i tipke

| Tipka | Što radi |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Pomiču pokazivač |
| Enter, dvoklik | Odašilje `ChosenEvent`, s prozorom kao `node` |
| 1 .. 9 | Odmah odabire prozor s tim brojem |

## Vidi također

- [`WindowList` u referentnom priručniku knjižnice](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [Prozori i izbornici](../10-windows-and-menus.md)
