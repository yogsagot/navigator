<!-- source: 4d80a046ef86 -->
# WindowList

Zoznam, ktorého riadky sú okná: `TWindowList` z DOS Navigatora, zoznam vnútri
[Správcu okien](window-manager-dialog.md). Každý riadok je číslo okna a jeho `list_name()`; kurzor je na okne, s ktorým
sa má niečo urobiť, takže sa nemusí synchronizovať žiadny súbežný zoznam.

![Zoznam troch okien v dialógovom okne, každé so svojím číslom](../../en/widgets/shots/window-list.svg)

## V značkovaní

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

Zoznam sa napĺňa z Pythonu: `dialog.windows.show(desktop.windows())`.

## V Pythone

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

`show(windows)` ich vypíše a každého nového okna sa raz opýta na jeho `list_name()`; okno s prázdnym názvom sa
vynechá. `selected` je okno pod kurzorom.

## Vlastnosti

`WindowList` je [ListViewer](list-viewer.md); jeho `items` sú okná.

| Vlastnosť | Predvolená hodnota | Čo to je |
|---|---|---|
| `items` | `[]` | Vypísané okná; nastavujú sa cez `show()`. |
| `cursor` | `0` | Riadok, na ktorom je kurzor. |
| `selected` | | Okno pod kurzorom alebo None. |

## Udalosti a klávesy

| Kláves | Čo robí |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Presúva kurzor |
| Enter, dvojité kliknutie | Vyšle `ChosenEvent`, ktorého `node` je okno |
| 1 .. 9 | Rovno vyberie okno s týmto číslom |

## Pozri tiež

- [`WindowList` v referenčnej príručke knižnice](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [Okná a ponuky](../10-windows-and-menus.md)
