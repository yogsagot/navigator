<!-- source: 4d80a046ef86 -->
# WindowList

Luettelo, jonka rivit ovat ikkunoita: DOS Navigatorin `TWindowList`, luettelo
[Ikkunoiden hallinnan](window-manager-dialog.md) sisällä. Kukin rivi on ikkunan numero ja sen `list_name()`;
kohdistin on ikkunassa, johon toiminto kohdistuu, joten mitään rinnakkaista luetteloa ei tarvitse pitää samassa
tahdissa.

![Kolmen ikkunan luettelo valintaikkunassa, kukin numeroineen](../../en/widgets/shots/window-list.svg)

## Merkintäkielellä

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

Luettelo täytetään Pythonista: `dialog.windows.show(desktop.windows())`.

## Pythonilla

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

`show(windows)` luettelee ne ja kysyy jokaiselta uudelta ikkunalta sen `list_name()`-nimen kerran; ikkuna, jonka nimi
on tyhjä, jätetään pois. `selected` on kohdistimen alla oleva ikkuna.

## Ominaisuudet

`WindowList` on [ListViewer](list-viewer.md); sen `items` ovat ikkunat.

| Ominaisuus | Oletus | Mikä se on |
|---|---|---|
| `items` | `[]` | Luetellut ikkunat; asetetaan metodilla `show()`. |
| `cursor` | `0` | Rivi, jolla kohdistin on. |
| `selected` | | Kohdistimen alla oleva ikkuna, tai None. |

## Tapahtumat ja näppäimet

| Näppäin | Mitä se tekee |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Siirtää kohdistinta |
| Enter, kaksoisnapsautus | Lähettää `ChosenEvent`-tapahtuman, jonka `node` on ikkuna |
| 1 .. 9 | Valitsee suoraan sen numeron ikkunan |

## Katso myös

- [`WindowList` kirjastoviitteessä](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [Ikkunat ja valikot](../10-windows-and-menus.md)
