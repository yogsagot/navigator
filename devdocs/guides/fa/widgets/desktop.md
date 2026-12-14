<!-- source: 1c0cf3dcafd1 -->
# Desktop

لایه‌ای که پنجره‌ها روی آن زندگی می‌کنند: `TDeskTop` در Turbo Vision، بدون پس‌زمینه‌اش. ترتیب پنجره‌ها را نگه می‌دارد
(صفحه‌کلید در اختیار پنجرهٔ بالایی است)، آن‌ها را از 1 تا 9 شماره‌گذاری می‌کند و فرمان‌های پنجره را اجرا می‌کند:
بزرگ‌نمایی، بعدی، بستن، کاشی، آبشاری، فهرست. میزکار خودش چیزی رسم نمی‌کند، پس هر چه پشت آن است میان پنجره‌ها دیده
می‌شود؛ اینجا آن چیز، الگوی میزکار DOS Navigator است.

![دو پنجرهٔ هم‌پوشان روی یک میزکار، دومی در بالا و فعال](../../en/widgets/shots/desktop.svg)

## در نشانه‌گذاری

پنجره‌هایی که به‌عنوان فرزندان میزکار اعلام شوند از آغاز روی آن هستند و به ترتیب شماره می‌گیرند؛ آخری در بالاست.
مستطیل‌های آن‌ها وضعیتی است که کاربر تغییر می‌دهد، پس با `=` داده می‌شوند و هرگز پیوند داده نمی‌شوند.

```nml
from navml.widgets.desktop import Desktop
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: Two windows to start with.
Workspace(Desktop):
    Window:
        id: folders
        title: "Folders"
        x = 2
        y = 1
        width = 26
        height = 9

        ListViewer:
            items: ["bin", "docs", "src", "tests"]
            framed: False
            anchors:
                fill: 1

    Window:
        id: notes
        title: "Notes"
        x = 18
        y = 4
        width = 34
        height = 10

        ListViewer:
            items: ["Release on Friday", "Answer the mail", "Back up /srv"]
            framed: False
            anchors:
                fill: 1
```

میزکار را جایی بگذارید که پنجره‌ها می‌توانند بروند، معمولاً پرکنندهٔ نوار میان نوار منو و نوار کلیدها؛ اندازهٔ آن را
هر کس که آن را جای می‌دهد پیوند می‌دهد، و هر پنجره وقتی میزکار کوچک شود به روی آن بازگردانده می‌شود.

## در Python

`open()` پنجره‌ای را در بالا می‌افزاید، شماره‌اش می‌دهد و صفحه‌کلید را به آن می‌سپارد:

<!-- shot: 56x16 -->
```python
from navml.widgets.desktop import Desktop
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window


def example() -> Desktop:
    desktop = Desktop(width=56, height=16)
    for title, x, y, items in (("Folders", 2, 1, ["bin", "docs", "src", "tests"]),
                               ("Notes", 18, 4, ["Release on Friday", "Answer the mail", "Back up /srv"])):
        window = Window(title=title, x=x, y=y, width=34 if title == "Notes" else 26, height=10)
        lines = ListViewer(parent=window, items=items, framed=False)
        lines.pin_edges(left=1, top=1, right=1, bottom=1)
        desktop.open(window)
    return desktop
```

سپس، در حالی که برنامه در حال اجراست:

```python
from navml.widgets.desktop import Desktop
from navml.widgets.window import Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
log = desktop.open(Window(title="Log", x=10, y=4, width=30, height=10))
desktop.active_window          # log: the last opened is on top
desktop.activate(notes)        # bring it forward, with the control that had its keyboard
desktop.window_numbered(1)     # notes: Win+1, or Alt+Shift+F1
desktop.tile()                 # Window > Tile; also cascade() and close_all()
```

## ویژگی‌ها و متدها

| نام | چیست |
|---|---|
| `active_window` | پنجرهٔ بالایی که صفحه‌کلید را در اختیار دارد؛ روی میزکار خالی `None`. واکنشی. |
| `open_windows` | پنجره‌ها به ترتیب آمدنشان، تاپلی که با باز یا بسته شدن هر پنجره جایگزین می‌شود. واکنشی: برای فهرست کردنشان به آن پیوند دهید. |
| `open(window)` | پنجره‌ای را در بالا می‌گذارد، شماره‌اش می‌دهد و صفحه‌کلید را به آن می‌سپارد. |
| `activate(window)` | پنجره‌ای را بالا می‌آورد و کنترلی را که آخرین بار صفحه‌کلیدش را داشت به آن بازمی‌گرداند. |
| `close_window(window)` | پنجره‌ای را برمی‌دارد؛ پنجرهٔ بعدی فعال می‌شود و شماره‌ها پشت سر هم می‌شوند. |
| `windows()` | پنجره‌ها، از پایین به بالا. |
| `window_numbered(n)` | پنجرهٔ شمارهٔ *n*، اگر باشد. |
| `next_window()`، `previous_window()` | پنجرهٔ بعدی یا قبلی را فعال می‌کند. |
| `tile()`، `cascade()`، `close_all()` | *پنجره > کاشی*، *آبشاری* و *بستن همه* در DOS Navigator. |

## رویدادها و کلیدها

| رویداد | چه زمانی |
|---|---|
| `OpenedEvent` | پنجره‌ای در حین اجرای برنامه باز شد. |
| `EmptiedEvent` | آخرین پنجره بسته شد. |

| کلید | کار آن |
|---|---|
| Ctrl+F5 | تغییر اندازه یا جابه‌جایی پنجرهٔ فعال |
| Alt+Z | بزرگ‌نمایی پنجرهٔ فعال |
| F9، Shift+F9 | پنجرهٔ بعدی یا قبلی |
| Ctrl+F4 | بستن پنجرهٔ فعال |
| Alt+0، Win+0 | فهرست پنجره‌ها |
| Win+1 .. Win+9، Alt+Shift+F1 .. F9 | پنجرهٔ آن شماره |

کلیدها پس از فرزندان خودِ پنجرهٔ فعال به میزکار می‌رسند، پس یک پنجره می‌تواند کلیدی را برای خودش بردارد.

## همچنین ببینید

- [`Desktop` در مرجع کتابخانه](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md)، [WindowList](window-list.md)، [WindowStrip](window-strip.md)،
  [WindowManagerDialog](window-manager-dialog.md)
- [پنجره‌ها و منوها](../10-windows-and-menus.md)
