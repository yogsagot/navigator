<!-- source: 4d80a046ef86 -->
# WindowList

Sąrašas, kurio eilutės yra langai: DOS Navigator `TWindowList`, sąrašas [Langų tvarkytuvės](window-manager-dialog.md)
viduje. Kiekviena eilutė yra lango numeris ir jo `list_name()`; žymeklis yra ant lango, su kuriuo bus veikiama, todėl
jokio lygiagretaus sąrašo palaikyti nereikia.

![Trijų langų sąrašas dialogo lange, kiekvienas su savo numeriu](../../en/widgets/shots/window-list.svg)

## Žymėjime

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

Sąrašas užpildomas iš Python: `dialog.windows.show(desktop.windows())`.

## Python kalba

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

`show(windows)` juos išvardija, kiekvieno naujo lango vieną kartą paklausdamas jo `list_name()`; langas tuščiu
pavadinimu praleidžiamas. `selected` yra langas po žymekliu.

## Savybės

`WindowList` yra [ListViewer](list-viewer.md); jo `items` yra langai.

| Savybė | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `items` | `[]` | Išvardyti langai; nustatomi per `show()`. |
| `cursor` | `0` | Eilutė, ant kurios yra žymeklis. |
| `selected` | | Langas po žymekliu arba None. |

## Įvykiai ir klavišai

| Klavišas | Ką jis daro |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Perkelia žymeklį |
| Enter, dvigubas spustelėjimas | Siunčia `ChosenEvent`, kurio `node` yra langas |
| 1 .. 9 | Iš karto pasirenka to numerio langą |

## Taip pat žr.

- [`WindowList` bibliotekos žinyne](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [Langai ir meniu](../10-windows-and-menus.md)
