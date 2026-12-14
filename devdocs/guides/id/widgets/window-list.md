<!-- source: 4d80a046ef86 -->
# WindowList

Daftar yang baris-barisnya adalah jendela: `TWindowList` milik DOS Navigator, daftar di dalam
[Pengelola Jendela](window-manager-dialog.md). Setiap baris berisi nomor jendela dan `list_name()`-nya; kursor berada
pada jendela yang akan ditindaklanjuti, sehingga tidak ada daftar paralel yang harus dijaga agar selaras.

![Daftar tiga jendela dalam kotak dialog, masing-masing dengan nomornya](../../en/widgets/shots/window-list.svg)

## Dalam markup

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

Daftar diisi dari Python: `dialog.windows.show(desktop.windows())`.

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

`show(windows)` mencantumkannya, dengan menanyakan `list_name()` setiap jendela baru satu kali; jendela yang namanya
kosong dilewati. `selected` adalah jendela di bawah kursor.

## Properti

`WindowList` adalah sebuah [ListViewer](list-viewer.md); `items`-nya adalah jendela-jendela itu.

| Properti | Bawaan | Artinya |
|---|---|---|
| `items` | `[]` | Jendela yang dicantumkan; disetel melalui `show()`. |
| `cursor` | `0` | Baris tempat kursor berada. |
| `selected` | | Jendela di bawah kursor, atau None. |

## Peristiwa dan tombol

| Tombol | Fungsinya |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Memindahkan kursor |
| Enter, klik ganda | Memancarkan `ChosenEvent`, dengan `node`-nya jendela itu |
| 1 .. 9 | Langsung memilih jendela dengan nomor itu |

## Lihat juga

- [`WindowList` di referensi pustaka](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [Jendela dan menu](../10-windows-and-menus.md)
