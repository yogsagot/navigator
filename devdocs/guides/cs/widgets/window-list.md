<!-- source: 4d80a046ef86 -->
# WindowList

Seznam, jehož řádky jsou okna: `TWindowList` z DOS Navigatoru, seznam uvnitř
[Správce oken](window-manager-dialog.md). Každý řádek je číslo okna a jeho `list_name()`; kurzor je na okně, se
kterým se má pracovat, takže se neudržuje žádný souběžný seznam.

![Seznam tří oken v dialogovém okně, každé se svým číslem](../../en/widgets/shots/window-list.svg)

## Ve značkování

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

Seznam se plní z Pythonu: `dialog.windows.show(desktop.windows())`.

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

`show(windows)` je vypíše a každého nového okna se jednou zeptá na jeho `list_name()`; okno s prázdným jménem se
vynechá. `selected` je okno pod kurzorem.

## Vlastnosti

`WindowList` je [ListViewer](list-viewer.md); jeho `items` jsou okna.

| Vlastnost | Výchozí | Co to je |
|---|---|---|
| `items` | `[]` | Vypsaná okna; nastavují se přes `show()`. |
| `cursor` | `0` | Řádek, na kterém je kurzor. |
| `selected` | | Okno pod kurzorem, nebo None. |

## Události a klávesy

| Klávesa | Co dělá |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Přesouvají kurzor |
| Enter, dvojklik | Vyšle `ChosenEvent`, jehož `node` je okno |
| 1 .. 9 | Rovnou vybere okno s tím číslem |

## Viz také

- [`WindowList` v referenční příručce knihovny](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [Okna a nabídky](../10-windows-and-menus.md)
