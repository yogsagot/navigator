<!-- source: 4d80a046ef86 -->
# WindowList

Qatorlari oynalar boʻlgan roʻyxat: DOS Navigator dagi `TWindowList`, [Oynalar menejeri](window-manager-dialog.md)
ichidagi roʻyxat. Har bir qator -- oynaning raqami va uning `list_name()` i; kursor amal bajariladigan oynada turadi,
shuning uchun parallel roʻyxatni moslab yuritish kerak emas.

![Muloqot oynasidagi uchta oyna roʻyxati, har biri oʻz raqami bilan](../../en/widgets/shots/window-list.svg)

## Belgilashda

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

Roʻyxat Python dan toʻldiriladi: `dialog.windows.show(desktop.windows())`.

## Python da

<!-- shot: 46x14 -->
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

`show(windows)` ularni roʻyxatga oladi va har bir yangi oynadan uning `list_name()` ini bir marta soʻraydi; nomi
boʻsh oyna roʻyxatga kiritilmaydi. `selected` -- kursor ostidagi oyna.

## Xususiyatlar

`WindowList` -- bu [ListViewer](list-viewer.md); uning `items` lari -- oynalar.

| Xususiyat | Standart | Nima u |
|---|---|---|
| `items` | `[]` | Roʻyxatdagi oynalar; `show()` orqali beriladi. |
| `cursor` | `0` | Kursor turgan qator. |
| `selected` | | Kursor ostidagi oyna yoki None. |

## Hodisalar va tugmalar

| Tugma | Nima qiladi |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Kursorni siljitadi |
| Enter, ikki marta bosish | `ChosenEvent` ni chiqaradi, uning `node` i -- oyna |
| 1 .. 9 | Shu raqamli oynani darhol tanlaydi |

## Shuningdek qarang

- [`WindowList` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [Oynalar va menyular](../10-windows-and-menus.md)
