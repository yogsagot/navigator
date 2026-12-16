<!-- source: 9c2100ae9b4a -->
# Tooltip

کادری که `tooltip` یک ویجت در آن نشان داده می‌شود: وقتی موس روی ویجتی که راهنمای ابزار دارد آرام بگیرد، navkit
یکی را کنار اشاره‌گر نمایش می‌دهد و با ورودی بعدی آن را برمی‌دارد. Shift+F11 راهنمای ابزارِ جایی را نشان می‌دهد که
صفحه‌کلید آنجاست، برای پایانه‌ای که آرام گرفتن اشاره‌گر را گزارش نمی‌دهد و برای کسی که دست به موس نمی‌برد. متن را
شما می‌دهید؛ برنامه کادر را می‌سازد.

![یک کادر گفتگو که جعبهٔ انتخاب دومش فوکوس دارد و راهنمای ابزار آن زیرش نشان داده شده است](../../en/widgets/shots/tooltip.svg)

## در نشانه‌گذاری

`tooltip` ویژگی هر ویجتی است، پس هر جا که ویجت اعلام شود یک خط است:

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: Copy's options, each explained by a tooltip.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 9
    title: "Copy"
    buttons: "ok"

    CheckBoxes:
        x: 3
        y: 2
        width: 34
        height: 2
        items: ["~K~eep dates", "Copy ~a~ccess rights"]
        tooltips: ["The copy gets the original's times", "Owner, group and mode as the original's"]
        tooltip: "How the copies are made"
```

یک cluster برای هر گزینه یک راهنمای ابزار می‌گیرد (`tooltips`)؛ گزینه‌ای که آن را ندارد `tooltip` خود cluster را
نشان می‌دهد. ویجتی که راهنمای ابزار ندارد آنچه نزدیک‌ترین نیای دارای آن می‌گوید را نشان می‌دهد.

## در Python

<!-- shot: 60x11 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="ok", modal_width=40, modal_height=9)
    options = CheckBoxes(parent=dialog, x=3, y=2, width=34, height=2,
                         items=["~K~eep dates", "Copy ~a~ccess rights"])
    options.tooltips = ["The copy gets the original's times", "Owner, group and mode as the original's"]
    options.tooltip = "How the copies are made"
    return dialog
```

تصویر، فشردن Shift+F11 روی جعبهٔ انتخاب دوم است: `app.show_focus_tooltip()` همین کار را از کد انجام می‌دهد. ویجتی
که چند چیز رسم می‌کند بر پایهٔ جا پاسخ می‌دهد، با بازنویسی `tooltip_at(x, y)`، و با `tooltip_anchor()` می‌گوید
صفحه‌کلید میان آن‌ها کجاست:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## کلیدها در راهنمای ابزار

یک رشتهٔ ساده همان‌گونه که هست نشان داده می‌شود، با همهٔ تیلداها، پس یک مسیر هرگز نیازی به escape کردن ندارد. برای
جدا کردن یک کلید با رنگ `key` راهنمای ابزار، متن را با `with_keys` بسازید که آن را `Markup` می‌کند:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## ویژگی‌ها

| روی هر ویجت | چیست |
|---|---|
| `tooltip` | آنچه آرام گرفتن موس روی آن نشان می‌دهد؛ `""` برای هیچ. |
| `tooltip_passes` | آیا، وقتی خودش راهنمای ابزار ندارد، می‌گذارد نیاهایش پاسخ دهند. روی نوار پیمایش یک فهرست `False`. |
| `tooltip_at(x, y)` | راهنمای ابزار در نقطه‌ای در مختصات خودش: `tooltip`، مگر آنکه بازنویسی شود. |
| `tooltip_anchor()` | جای صفحه‌کلید در آن، برای Shift+F11: مکان‌نمای متن، وگرنه گوشه. |

| روی برنامه | چیست |
|---|---|
| `tooltip_delay` | میلی‌ثانیه‌هایی که اشاره‌گر پیش از نمایش کادر آرام می‌گیرد. |
| `show_focus_tooltip()` | راهنمای ابزارِ جای صفحه‌کلید را همین حالا نشان می‌دهد؛ جایی که نباشد `False`. |

خود ویجت `Tooltip` دارای `text` (هر خط با یک `\n`) و `anchor`، خانهٔ اشاره‌گر، است. خودش را یک خانه پایین‌تر و
راست‌تر از لنگر جا می‌دهد، یا چپ یا بالای آن اگر از لبه بگذرد، و خط‌های پهن‌تر از صفحه را می‌شکند. بخش `::key` آن
کلیدهای نام‌برده در `Markup` را رنگ می‌کند.

## همچنین ببینید

- [`Tooltip` در مرجع کتابخانه](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md)، کادری که خودش می‌رود
- [Widget](widget.md)، جایی که `tooltip` اعلام می‌شود
