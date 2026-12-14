<!-- source: 4d80a046ef86 -->
# WindowList

فهرستی که ردیف‌هایش پنجره‌ها هستند: `TWindowList` در DOS Navigator، فهرست درون
[مدیر پنجره‌ها](window-manager-dialog.md). هر ردیف شمارهٔ پنجره و `list_name()` آن است؛ مکان‌نما روی پنجره‌ای است که
باید روی آن کاری انجام شود، پس هیچ فهرست موازی‌ای هم‌گام نگه داشته نمی‌شود.

![فهرستی از سه پنجره در یک کادر گفتگو، هر کدام با شماره‌اش](../../en/widgets/shots/window-list.svg)

## در نشانه‌گذاری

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

فهرست از Python پر می‌شود: `dialog.windows.show(desktop.windows())`.

## در Python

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

`show(windows)` آن‌ها را فهرست می‌کند و از هر پنجرهٔ تازه یک بار `list_name()` آن را می‌پرسد؛ پنجره‌ای که نامش
خالی است کنار گذاشته می‌شود. `selected` پنجرهٔ زیر مکان‌نماست.

## ویژگی‌ها

`WindowList` یک [ListViewer](list-viewer.md) است؛ `items` آن پنجره‌ها هستند.

| ویژگی | پیش‌فرض | چیست |
|---|---|---|
| `items` | `[]` | پنجره‌های فهرست‌شده؛ از راه `show()` تنظیم می‌شوند. |
| `cursor` | `0` | ردیفی که مکان‌نما روی آن است. |
| `selected` | | پنجرهٔ زیر مکان‌نما، یا None. |

## رویدادها و کلیدها

| کلید | کار آن |
|---|---|
| Up، Down، PgUp، PgDn، Home، End | جابه‌جا کردن مکان‌نما |
| Enter، دوبار کلیک | فرستادن `ChosenEvent`، با پنجره به‌عنوان `node` آن |
| 1 .. 9 | انتخاب یکبارهٔ پنجره‌ای با آن شماره |

## همچنین ببینید

- [`WindowList` در مرجع کتابخانه](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md)، [ListViewer](list-viewer.md)، [Window](window.md)
- [پنجره‌ها و منوها](../10-windows-and-menus.md)
