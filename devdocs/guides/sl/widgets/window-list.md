<!-- source: 4d80a046ef86 -->
# WindowList

Seznam, katerega vrstice so okna: `TWindowList` iz DOS Navigatorja, seznam v
[Upravitelju oken](window-manager-dialog.md). Vsaka vrstica je številka okna in njegov `list_name()`; kazalec je na
oknu, s katerim se bo delalo, zato ni treba vzdrževati vzporednega seznama.

![Seznam treh oken v pogovornem oknu, vsako s svojo številko](../../en/widgets/shots/window-list.svg)

## V oznakah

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

Seznam se izpolni iz Pythona: `dialog.windows.show(desktop.windows())`.

## V Pythonu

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

`show(windows)` jih navede in vsako novo okno enkrat vpraša za njegov `list_name()`; okno s praznim imenom je
izpuščeno. `selected` je okno pod kazalcem.

## Lastnosti

`WindowList` je [ListViewer](list-viewer.md); njegovi `items` so okna.

| Lastnost | Privzeto | Kaj je |
|---|---|---|
| `items` | `[]` | Navedena okna; nastavljena prek `show()`. |
| `cursor` | `0` | Vrstica, na kateri je kazalec. |
| `selected` | | Okno pod kazalcem ali None. |

## Dogodki in tipke

| Tipka | Kaj naredi |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Premakne kazalec |
| Enter, dvoklik | Odda `ChosenEvent`, njegov `node` je okno |
| 1 .. 9 | Takoj izbere okno s to številko |

## Glejte tudi

- [`WindowList` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [Okna in meniji](../10-windows-and-menus.md)
