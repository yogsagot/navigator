<!-- source: 7ab097e11283 -->
# Window

پنجره‌ای قاب‌دار روی یک [Desktop](desktop.md) که کاربر می‌تواند بکشد، اندازه‌اش را تغییر دهد، بزرگ‌نمایی کند و
ببندد: `TWindow` در Turbo Vision. پنجره‌ها روی هم می‌افتند؛ بالاترین آن‌ها فعال است و صفحه‌کلید را دارد.

![پنجره‌ای با عنوان «Bookmarks» که یک فهرست در خود دارد](../../en/widgets/shots/window.svg)

## در نشانه‌گذاری

```nml
from navml.commands import CloseWindow
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: A list of bookmarks, in a window of its own.
BookmarkWindow(Window):
    title: "Bookmarks"
    help_topic: "bookmarks.md"
    x = 10
    y = 3
    width = 40
    height = 12
    min_width: 24
    first_focus: list

    keys:
        escape: CloseWindow

    ListViewer:
        id: list
        framed: False
        anchors:
            fill: 1
```

مستطیل وضعیت است: کشیدن، تغییر اندازه و بزرگ‌نمایی به `x`، `y`، `width` و `height` مقدار می‌دهند، پس مقدارهای
آغازینشان را با `=` بدهید، هرگز با پیوند.

## در Python

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window


def example() -> Window:
    window = Window(title="Bookmarks", x=5, y=1, width=40, height=10, min_width=24)
    places = ListViewer(parent=window, framed=False)
    places.pin_edges(left=1, right=1, top=1, bottom=1)   # markup's `anchors: fill: 1`
    places.items = ["/home/user", "/etc", "/var/log", "/srv/backup", "/tmp"]
    window.first_focus = places
    return window
```

پنجره با باز شدن روی یک میزکار نشان داده می‌شود، که آن را شماره‌گذاری می‌کند، بالای همه می‌گذارد و صفحه‌کلید را به
آن می‌دهد:

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## ویژگی‌ها

| ویژگی | پیش‌فرض | چیست |
|---|---|---|
| `title` | `""` | در وسط لبهٔ بالا نشان داده می‌شود. |
| `number` | `0` | جایگاهش در Win+1 .. Win+9 و نوار پنجره‌ها؛ میزکار آن را می‌دهد. |
| `closable` | `True` | آیا نماد `[■]` رسم می‌شود و پنجره را می‌بندد. |
| `zoomable` | `True` | آیا نماد `[↑]` رسم می‌شود و دوبار کلیک روی عنوان بزرگ‌نمایی می‌کند. |
| `resizable` | `True` | آیا گوشهٔ پایین-راست دستگیرهٔ تغییر اندازه است. |
| `tileable` | `True` | آیا *پنجره > کاشی* و *آبشاری* آن را می‌چینند. |
| `min_width`، `min_height` | `16`، `6` | کوچک‌ترین اندازه‌ای که تغییر اندازه می‌تواند به آن بدهد. |
| `zoomed` | `False` | پر کردن کل میزکار؛ با `toggle_zoom()` تغییر وضعیت می‌دهد، هرگز پیوند داده نمی‌شود. |
| `first_focus` | `None` | کنترلی که هر بار پنجره فعال می‌شود صفحه‌کلید به آن می‌رود. |
| `local_menu` | `None` | منویی که کلیک راست یا Shift+F10 روی آن باز می‌کند؛ [ContextMenu](context-menu.md) را ببینید. |
| `help_topic` | `""` | آنچه F1 نشان می‌دهد تا وقتی پنجره فعال است. |

پنجره‌ای که چیزی برای از دست دادن دارد از `must_ask()` مقدار `True` برمی‌گرداند و در `ask_to_close()` می‌پرسد؛ نماد
بستن، Ctrl+F4، *بستن همه* و خروج از برنامه از راه این دو می‌گذرند.

## کلیدها

کلیدهای میزکار روی پنجرهٔ فعال عمل می‌کنند:

| کلید | کار آن |
|---|---|
| Ctrl+F5 | اندازه و جابه‌جایی: کلیدهای جهت‌نما جابه‌جا می‌کنند، Shift+جهت‌نما اندازه را تغییر می‌دهد، Enter نگه می‌دارد، Esc برمی‌گرداند |
| Alt+Z | بزرگ‌نمایی، یا بازگشت |
| F9، Shift+F9 | پنجرهٔ بعدی یا قبلی |
| Ctrl+F4 | بستن |
| Alt+0 | فهرست پنجره‌ها ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | پنجره‌ای با آن شماره |

کشیدن عنوان آن را جابه‌جا می‌کند، کشیدن دستگیره اندازه‌اش را تغییر می‌دهد، و کلیک روی `[■]` آن را می‌بندد.

## همچنین ببینید

- [`Window` در مرجع کتابخانه](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md)، [WindowStrip](window-strip.md)، [WindowManagerDialog](window-manager-dialog.md)
- [پنجره‌ها و منوها](../10-windows-and-menus.md)
