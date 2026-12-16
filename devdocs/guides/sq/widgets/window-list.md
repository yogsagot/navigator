<!-- source: 4d80a046ef86 -->
# WindowList

Një listë rreshtat e së cilës janë dritare: `TWindowList` i DOS Navigator, lista brenda [Menaxherit të dritareve](window-manager-dialog.md). Çdo rresht është numri i dritares dhe `list_name()` i saj; kursori ndodhet te dritarja mbi të cilën do të veprohet, kështu që nuk mbahet në hap asnjë listë paralele.

![Një listë me tre dritare në një kuti dialogu, secila me numrin e vet](../../en/widgets/shots/window-list.svg)

## Në shënjim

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

Lista mbushet nga Python: `dialog.windows.show(desktop.windows())`.

## Në Python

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

`show(windows)` i rendit ato, duke e pyetur çdo dritare të re një herë për `list_name()` e saj; një dritare me emër bosh lihet jashtë. `selected` është dritarja nën kursor.

## Vetitë

`WindowList` është një [ListViewer](list-viewer.md); `items` e saj janë dritaret.

| Vetia | Parazgjedhja | Çfarë është |
|---|---|---|
| `items` | `[]` | Dritaret e renditura; caktohen përmes `show()`. |
| `cursor` | `0` | Rreshti ku ndodhet kursori. |
| `selected` | | Dritarja nën kursor, ose None. |

## Ngjarjet dhe tastet

| Tasti | Çfarë bën |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Lëvizin kursorin |
| Enter, një klikim i dyfishtë | Lëshojnë `ChosenEvent`, me `node` dritaren |
| 1 .. 9 | Zgjedhin menjëherë dritaren me atë numër |

## Shihni edhe

- [`WindowList` në referencën e bibliotekës](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [Dritaret dhe menytë](../10-windows-and-menus.md)
