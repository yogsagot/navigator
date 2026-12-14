<!-- source: 4d80a046ef86 -->
# WindowList

Lista, której wierszami są okna: `TWindowList` z DOS Navigatora, lista wewnątrz
[Menedżera okien](window-manager-dialog.md). Każdy wiersz to numer okna i jego `list_name()`; kursor stoi na oknie,
na którym ma się działać, więc żadna równoległa lista nie jest utrzymywana w zgodzie.

![Lista trzech okien w oknie dialogowym, każde ze swoim numerem](../../en/widgets/shots/window-list.svg)

## W znacznikach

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

Listę wypełnia się z Pythona: `dialog.windows.show(desktop.windows())`.

## W Pythonie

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

`show(windows)` je wypisuje, pytając każde nowe okno raz o jego `list_name()`; okno z pustą nazwą jest pomijane.
`selected` to okno pod kursorem.

## Właściwości

`WindowList` jest [ListViewer](list-viewer.md); jego `items` to okna.

| Właściwość | Domyślnie | Co to jest |
|---|---|---|
| `items` | `[]` | Wypisane okna; ustawiane przez `show()`. |
| `cursor` | `0` | Wiersz, na którym jest kursor. |
| `selected` | | Okno pod kursorem albo None. |

## Zdarzenia i klawisze

| Klawisz | Co robi |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Przesuwają kursor |
| Enter, dwuklik | Emitują `ChosenEvent`, którego `node` to okno |
| 1 .. 9 | Od razu wybierają okno o tym numerze |

## Zobacz też

- [`WindowList` w dokumentacji biblioteki](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [Okna i menu](../10-windows-and-menus.md)
