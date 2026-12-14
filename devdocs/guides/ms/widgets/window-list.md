<!-- source: 4d80a046ef86 -->
# WindowList

Senarai yang baris-barisnya ialah tetingkap: `TWindowList` DOS Navigator, senarai di dalam [Pengurus Tetingkap](window-manager-dialog.md). Setiap baris ialah nombor tetingkap dan `list_name()` miliknya; kursor berada pada tetingkap yang hendak diambil tindakan, jadi tiada senarai selari yang perlu diselaraskan.

![Senarai tiga tetingkap dalam kotak dialog, setiap satu dengan nombornya](../../en/widgets/shots/window-list.svg)

## Dalam penanda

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

Senarai itu diisi dari Python: `dialog.windows.show(desktop.windows())`.

## Dalam Python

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

`show(windows)` menyenaraikannya, dengan meminta `list_name()` setiap tetingkap baharu sekali sahaja; tetingkap yang namanya kosong ditinggalkan. `selected` ialah tetingkap di bawah kursor.

## Sifat

`WindowList` ialah sebuah [ListViewer](list-viewer.md); `items` miliknya ialah tetingkap-tetingkap itu.

| Sifat | Lalai | Maksudnya |
|---|---|---|
| `items` | `[]` | Tetingkap yang disenaraikan; ditetapkan melalui `show()`. |
| `cursor` | `0` | Baris tempat kursor berada. |
| `selected` | | Tetingkap di bawah kursor, atau None. |

## Peristiwa dan kekunci

| Kekunci | Fungsinya |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Menggerakkan kursor |
| Enter, klik dua kali | Memancarkan `ChosenEvent`, dengan `node` ialah tetingkap itu |
| 1 .. 9 | Memilih tetingkap bernombor itu serta-merta |

## Lihat juga

- [`WindowList` dalam rujukan pustaka](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [Tetingkap dan menu](../10-windows-and-menus.md)
