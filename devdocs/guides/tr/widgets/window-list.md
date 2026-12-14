<!-- source: 4d80a046ef86 -->
# WindowList

Satırları pencereler olan bir liste: DOS Navigator'ın `TWindowList`'i, [Pencere yöneticisi](window-manager-dialog.md)'nin içindeki liste. Her satır pencerenin numarası ve `list_name()`'idir; imleç, üzerinde işlem yapılacak penceredir, bu yüzden eşzamanlı tutulacak paralel bir liste yoktur.

![Bir iletişim kutusunda, her biri numarasıyla üç pencereden oluşan bir liste](../../en/widgets/shots/window-list.svg)

## İşaretleme dilinde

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

Liste Python'dan doldurulur: `dialog.windows.show(desktop.windows())`.

## Python'da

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

`show(windows)` pencereleri listeler ve her yeni pencereye `list_name()`'ini bir kez sorar; adı boş olan pencere dışarıda bırakılır. `selected`, imlecin altındaki penceredir.

## Özellikler

`WindowList` bir [ListViewer](list-viewer.md)'dır; `items`'ı pencerelerdir.

| Özellik | Varsayılan | Nedir |
|---|---|---|
| `items` | `[]` | Listelenen pencereler; `show()` ile atanır. |
| `cursor` | `0` | İmlecin üzerinde olduğu satır. |
| `selected` | | İmlecin altındaki pencere, ya da None. |

## Olaylar ve tuşlar

| Tuş | Ne yapar |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | İmleci taşır |
| Enter, çift tıklama | `node`'u pencere olan bir `ChosenEvent` yayar |
| 1 .. 9 | O numaradaki pencereyi doğrudan seçer |

## Ayrıca bakınız

- [`WindowList`, kütüphane başvurusunda](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [Pencereler ve menüler](../10-windows-and-menus.md)
