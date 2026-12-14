<!-- source: 4d80a046ef86 -->
# WindowList

Lista, amelynek sorai ablakok: a DOS Navigator `TWindowList`-je, a lista az
[Ablakkezelő](window-manager-dialog.md) belsejében. Minden sor az ablak száma és a `list_name()`-je; a kurzor azon az
ablakon áll, amelyen műveletet kell végezni, így nem kell párhuzamos listát szinkronban tartani.

![Három ablak listája egy párbeszédablakban, mindegyik a számával](../../en/widgets/shots/window-list.svg)

## A jelölőnyelvben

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

A listát Pythonból töltik fel: `dialog.windows.show(desktop.windows())`.

## Pythonban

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

A `show(windows)` felsorolja őket, minden új ablaktól egyszer kérve a `list_name()`-jét; az az ablak, amelynek a neve
üres, kimarad. A `selected` a kurzor alatti ablak.

## Tulajdonságok

A `WindowList` egy [ListViewer](list-viewer.md); az `items`-ei az ablakok.

| Tulajdonság | Alapérték | Mi ez |
|---|---|---|
| `items` | `[]` | A felsorolt ablakok; a `show()`-n át állítható. |
| `cursor` | `0` | A sor, amelyen a kurzor áll. |
| `selected` | | A kurzor alatti ablak, vagy None. |

## Események és billentyűk

| Billentyű | Mit csinál |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Mozgatja a kurzort |
| Enter, dupla kattintás | `ChosenEvent`-et bocsát ki, a `node`-ja az ablak |
| 1 .. 9 | Azonnal kiválasztja az adott számú ablakot |

## Lásd még

- [`WindowList` a könyvtári referenciában](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [Ablakok és menük](../10-windows-and-menus.md)
