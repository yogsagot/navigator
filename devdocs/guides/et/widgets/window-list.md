<!-- source: 4d80a046ef86 -->
# WindowList

Loend, mille read on aknad: DOS Navigatori `TWindowList`, loend [aknahalduri](window-manager-dialog.md) sees. Iga rida
on akna number ja selle `list_name()`; kursor on aknal, millega midagi teha, nii et paralleelset loendit kooskõlas
hoidma ei pea.

![Kolme akna loend dialoogiaknas, igaüks oma numbriga](../../en/widgets/shots/window-list.svg)

## Märgistuses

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

Loend täidetakse Pythonist: `dialog.windows.show(desktop.windows())`.

## Pythonis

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

`show(windows)` loetleb need, küsides igalt uuelt aknalt korra selle `list_name()`; aken, mille nimi on tühi, jäetakse
välja. `selected` on kursori all olev aken.

## Omadused

`WindowList` on [ListViewer](list-viewer.md); selle `items` on aknad.

| Omadus | Vaikimisi | Mis see on |
|---|---|---|
| `items` | `[]` | Loetletud aknad; määratakse meetodiga `show()`. |
| `cursor` | `0` | Rida, millel kursor on. |
| `selected` | | Kursori all olev aken või None. |

## Sündmused ja klahvid

| Klahv | Mida see teeb |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Liigutab kursorit |
| Enter, topeltklõps | Saadab sündmuse `ChosenEvent`, mille `node` on aken |
| 1 .. 9 | Valib otsekohe selle numbriga akna |

## Vaata ka

- [`WindowList` teegi teatmikus](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [Aknad ja menüüd](../10-windows-and-menus.md)
