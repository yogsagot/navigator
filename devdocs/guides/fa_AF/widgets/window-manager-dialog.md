<!-- source: 52603f794f43 -->
# WindowManagerDialog

*پنجره > فهرست* (Alt+0): *Windows Manager* در DOS Navigator. پنجره‌های یک [Desktop](desktop.md) را، رویی‌ترین در آغاز، در یک [WindowList](window-list.md) فهرست می‌کند؛ *تأیید* با پنجرهٔ زیر مکان‌نما پاسخ می‌دهد و *بستن* آن پنجره را می‌بندد و تا وقتی پنجره‌ای مانده است باز می‌ماند.

![Windows Manager که سه پنجره را فهرست می‌کند](../../en/widgets/shots/window-manager-dialog.svg)

میزکار خودش آن را برای فرمان `WindowManager` باز می‌کند (Alt+0، Win+0) و پنجرهٔ برگزیده را به جلو می‌آورد، از این رو برنامه معمولاً به چیزی جز آن کلید نیاز ندارد.

## در نشانه‌گذاری

سندی از آن مشتق می‌شود تا آنچه را می‌گوید یا صفحهٔ راهنمایی را که دکمهٔ *راهنما* درخواست می‌کند تغییر دهد؛ در نیمهٔ دست‌نویس، فهرست `windows` است و دکمه‌ها `pick`، `shut`، `abandon` و `helper`:

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## در Python

<!-- shot: 74x17 -->
```python
from navml.widgets import Desktop, Window
from navml.widgets.window_manager import WindowManagerDialog


def example() -> WindowManagerDialog:
    desktop = Desktop(width=80, height=23)
    for title in ("Notes", "Log", "Bookmarks"):
        desktop.open(Window(title=title, width=30, height=8))
    return WindowManagerDialog(desktop)
```

آن را مانند هر کادر گفتگوی دیگری اجرا کنید، از وظیفه‌ای که گرداننده آغاز می‌کند، هرگز با await درون خود گرداننده:

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## ویژگی‌ها

| نام | چیست |
|---|---|
| `desktop` | میزکاری که پنجره‌هایش فهرست می‌شوند؛ آرگومان سازنده. |
| `windows` | همان [WindowList](window-list.md). |
| `refresh()` | پنجره‌های نمایان میزکار را دوباره فهرست می‌کند، رویی‌ترین در آغاز. |
| `accept()` | پنجرهٔ زیر مکان‌نما: پاسخ کادر گفتگو. |
| `close_selected()` | پنجرهٔ زیر مکان‌نما را می‌بندد و اگر لازم باشد نخست می‌پرسد. |

یک [Dialog](dialog.md) به اندازهٔ ۷۰ در ۱۴ است و همهٔ مستطیل‌هایش همان مستطیل‌های اصلی‌اند. تا وقتی پنجرهٔ زیر مکان‌نما `closable` نیست، *بستن* خاکستری است و وقتی آخرین پنجره بسته شود، کادر گفتگو نیز بسته می‌شود.

## کلیدها

| کلید | کار آن |
|---|---|
| Enter، Alt+K | پاسخ با پنجرهٔ زیر مکان‌نما |
| Alt+L | بستن آن پنجره |
| 1 .. 9 | پاسخ با پنجره‌ای که آن شماره را دارد |
| Esc | لغو |
| Alt+H | راهنما: فرمان `Help` برنامه |

## همچنین ببینید

- [`WindowManagerDialog` در مرجع کتابخانه](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md)، [Window](window.md)، [Desktop](desktop.md)، [Dialog](dialog.md)
- [پنجره‌ها و منوها](../10-windows-and-menus.md)
