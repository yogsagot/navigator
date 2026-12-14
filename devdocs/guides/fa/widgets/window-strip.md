<!-- source: f217fd9d443a -->
# WindowStrip

پنجره‌های یک [Desktop](desktop.md) روی یک خط، با شماره، پنجرهٔ بالایی نشانه‌دار؛ کلیک روی یکی آن را جلو می‌آورد و
چرخ ماوس میان آن‌ها گام برمی‌دارد. Navigator آن را در انتهای راست نوار منوی خود می‌گذارد. تا وقتی کمتر از دو پنجره
باشد چیزی رسم نمی‌کند، چون یک پنجره هیچ‌گاه از دید پنهان نیست.

![یک نوار منو با نوار پنجره‌ها در انتهای راستش، بالای سه پنجره](../../en/widgets/shots/window-strip.svg)

## در نشانه‌گذاری

```nml
from navml.widgets.desktop import Desktop
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.window_strip import WindowStrip

#: A menu bar over a desktop, the windows listed at the bar's right end.
Screen:
    Desktop:
        id: desktop
        y: 1
        anchors:
            left: 0
            right: 0
            bottom: 0

    MenuBar:
        id: menu
        y: 0
        height: 1
        anchors:
            left: 0
            right: 0

    WindowStrip:
        desktop: desktop
        labels: True
        align: "right"
        y: 0
        height: 1
        anchors:
            left: 10
            right: 1
```

نوار پنجره‌ها پس از نوار منو می‌آید تا روی آن رسم شود.

## در Python

<!-- shot: 60x12 -->
```python
from navkit.widget import Widget
from navml.widgets import Desktop, Window
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.window_strip import WindowStrip


def example() -> Widget:
    screen = Widget()
    desktop = Desktop(parent=screen)
    desktop.pin_rect(0, 1, 60, 11)
    for k, title in enumerate(("Notes", "Log", "Bookmarks")):
        desktop.open(Window(title=title, x=2 + 6 * k, y=1 + 2 * k, width=30, height=6))
    bar = MenuBar(parent=screen)
    bar.pin_rect(0, 0, 60, 1)
    bar.add_submenu("~F~ile")
    # Bound, not assigned: a plain parent lays an assigned rectangle out to its own size.
    strip = WindowStrip(parent=screen)
    strip.pin_rect(10, 0, 49, 1)
    strip.desktop = desktop
    strip.labels = True
    strip.align = "right"
    return screen
```

## ویژگی‌ها

| ویژگی | پیش‌فرض | چیست |
|---|---|---|
| `desktop` | `None` | میزکاری که پنجره‌هایش فهرست می‌شوند. |
| `labels` | `False` | اینکه یک تراشه (chip) پس از شماره‌اش `short_name()` پنجره را هم داشته باشد یا نه. |
| `align` | `"left"` | تراشه‌ها به کدام سر پهنای آن می‌چسبند: `"left"` یا `"right"`. |

نام‌هایی که برای پهنا بیش از حد بلندند به‌طور یکسان کوتاه می‌شوند، تا جایی که فقط شماره‌ها بمانند؛ آنچه باز هم جا
نشود در انتها به شکل `+3` شمرده می‌شود. راهنمای ابزار یک تراشه نام کامل پنجره‌اش و کلیدی است که آن را جلو می‌آورد.

بخش‌های آن برای برگهٔ سبک: `WindowStrip::chip` و `WindowStrip::number`، هر کدام با `:selected` برای پنجرهٔ بالایی.

## رویدادها و کلیدها

هیچ کلیدی نمی‌گیرد. کلیک روی یک تراشه آن پنجره را فعال می‌کند؛ چرخ ماوس روی نوار پنجره‌ها شمارهٔ بعدی یا قبلی را
جلو می‌آورد و از آخری به اولی دور می‌زند.

## همچنین ببینید

- [`WindowStrip` در مرجع کتابخانه](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md)، [Window](window.md)، [WindowList](window-list.md)
- [پنجره‌ها و منوها](../10-windows-and-menus.md)
