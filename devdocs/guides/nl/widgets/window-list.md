<!-- source: 4d80a046ef86 -->
# WindowList

Een lijst waarvan de rijen vensters zijn: DOS Navigator's `TWindowList`, de lijst binnen het
[Vensterbeheer](window-manager-dialog.md). Elke rij is het nummer van het venster en zijn `list_name()`; de cursor
staat op het venster waarop gehandeld wordt, dus er wordt geen parallelle lijst bijgehouden.

![Een lijst van drie vensters in een dialoogvenster, elk met zijn nummer](../../en/widgets/shots/window-list.svg)

## In opmaak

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

De lijst wordt vanuit Python gevuld: `dialog.windows.show(desktop.windows())`.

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

`show(windows)` toont ze in de lijst en vraagt elk nieuw venster eenmaal om zijn `list_name()`; een venster met een
lege naam wordt weggelaten. `selected` is het venster onder de cursor.

## Eigenschappen

`WindowList` is een [ListViewer](list-viewer.md); zijn `items` zijn de vensters.

| Eigenschap | Standaard | Wat het is |
|---|---|---|
| `items` | `[]` | De getoonde vensters; ingesteld via `show()`. |
| `cursor` | `0` | De rij waarop de cursor staat. |
| `selected` | | Het venster onder de cursor, of None. |

## Events en toetsen

| Toets | Wat het doet |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | De cursor verplaatsen |
| Enter, een dubbelklik | `ChosenEvent` uitzenden, met als `node` het venster |
| 1 .. 9 | Het venster met dat nummer meteen kiezen |

## Zie ook

- [`WindowList` in de bibliotheekreferentie](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [Vensters en menu's](../10-windows-and-menus.md)
