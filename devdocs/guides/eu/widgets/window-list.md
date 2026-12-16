<!-- source: 4d80a046ef86 -->
# WindowList

Errenkadak leihoak dituen zerrenda: DOS Navigator-en `TWindowList`, [Leiho-kudeatzailea](window-manager-dialog.md) barruko zerrenda. Errenkada bakoitza leihoaren zenbakia eta haren `list_name()` da; kurtsorea ekintza jasoko duen leihoan dago, beraz ez da zerrenda paralelorik sinkronizatuta mantentzen.

![Hiru leihoren zerrenda bat elkarrizketa-koadro batean, bakoitza bere zenbakiarekin](../../en/widgets/shots/window-list.svg)

## Markaketan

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

Zerrenda Python-etik betetzen da: `dialog.windows.show(desktop.windows())`.

## Pythonen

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

`show(windows)` metodoak zerrendatu egiten ditu, leiho berri bakoitzari bere `list_name()` behin eskatuz; izena hutsik duen leihoa kanpoan geratzen da. `selected` kurtsorearen azpiko leihoa da.

## Propietateak

`WindowList` [ListViewer](list-viewer.md) bat da; haren `items` leihoak dira.

| Propietatea | Lehenetsia | Zer den |
|---|---|---|
| `items` | `[]` | Zerrendatutako leihoak; `show()` bidez ezartzen dira. |
| `cursor` | `0` | Kurtsorea dagoen errenkada. |
| `selected` | | Kurtsorearen azpiko leihoa, edo None. |

## Gertaerak eta teklak

| Tekla | Zer egiten duen |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Kurtsorea mugitu |
| Enter, klik bikoitza | `ChosenEvent` igorri, haren `node` leihoa dela |
| 1 .. 9 | Zenbaki horretako leihoa zuzenean aukeratu |

## Ikusi hauek ere

- [`WindowList` liburutegiaren erreferentzian](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [Leihoak eta menuak](../10-windows-and-menus.md)
