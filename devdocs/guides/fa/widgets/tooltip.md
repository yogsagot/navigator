<!-- source: 9c2100ae9b4a -->
# Tooltip

جعبه‌ای که `tooltip` یک ویجت در آن نمایش داده می‌شود: وقتی ماوس روی ویجتی که راهنمای ابزار دارد ثابت بماند، navkit
یکی کنار اشاره‌گر نشان می‌دهد و با ورودی بعدی آن را برمی‌دارد. Shift+F11 راهنمای ابزارِ جایی را که صفحه‌کلید هست نشان
می‌دهد، برای پایانه‌ای که ثابت ماندن اشاره‌گر را گزارش نمی‌دهد و برای کسی که دست به ماوس نمی‌برد. متن را شما
می‌دهید؛ جعبه را برنامه می‌سازد.

![یک کادر گفتگو که جعبهٔ انتخاب دومش فوکوس دارد و راهنمای ابزارش زیر آن نمایش داده شده است](../../en/widgets/shots/tooltip.svg)

## در نشانه‌گذاری

`tooltip` ویژگی هر ویجتی است، پس هر جا ویجت اعلام شود تنها یک خط است:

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

یک خوشه (cluster) برای هر گزینه یک راهنمای ابزار می‌گیرد (`tooltips`)؛ گزینه‌ای که راهنمای ابزار نداشته باشد
`tooltip` خود خوشه را نشان می‌دهد. ویجتی که راهنمای ابزار ندارد، آنچه را نشان می‌دهد که نزدیک‌ترین نیای دارای
راهنمای ابزار می‌گوید.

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
که چند چیز رسم می‌کند، با بازنویسی `tooltip_at(x, y)` بر اساس جا پاسخ می‌دهد و با `tooltip_anchor()` می‌گوید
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

رشتهٔ ساده همان‌طور که هست نمایش داده می‌شود، همراه با تیلداها و هر چیز دیگرش، پس یک مسیر هرگز به گریز (escape) نیاز ندارد. برای
آنکه کلیدی با رنگ `key` راهنمای ابزار متمایز شود، متن را با `with_keys` بسازید که آن را `Markup` می‌کند:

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
| `tooltip` | آنچه ثابت ماندن ماوس روی آن نشان می‌دهد؛ `""` برای هیچ. |
| `tooltip_passes` | اینکه وقتی راهنمای ابزار خودش را ندارد، به نیاکانش اجازهٔ پاسخ دادن بدهد یا نه. روی نوار پیمایش یک فهرست `False` است. |
| `tooltip_at(x, y)` | راهنمای ابزار در یک نقطه با مختصات خود ویجت: `tooltip`، مگر آنکه بازنویسی شود. |
| `tooltip_anchor()` | جایی که صفحه‌کلید در آن است، برای Shift+F11: مکان‌نمای متن، وگرنه گوشه. |

| روی برنامه | چیست |
|---|---|
| `tooltip_delay` | چند میلی‌ثانیه اشاره‌گر ثابت بماند تا جعبه نمایش داده شود. |
| `show_focus_tooltip()` | راهنمای ابزار صفحه‌کلید را همین حالا نشان می‌دهد؛ جایی که نیست، `False`. |

خود ویجت `Tooltip`، `text` (هر خط با یک `\n`) و `anchor`، خانهٔ اشاره‌گر، را دارد. خودش را یک خانه پایین‌تر و
راست‌تر از لنگر می‌گذارد، یا جایی که از لبه بگذرد، چپ‌تر یا بالاتر از آن، و خط‌های پهن‌تر از صفحه را می‌شکند. بخش
`::key` آن کلیدهایی را که در `Markup` نام برده شده‌اند رنگ می‌کند.

## همچنین ببینید

- [`Tooltip` در مرجع کتابخانه](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md)، جعبه‌ای که خودش می‌رود
- [Widget](widget.md)، جایی که `tooltip` اعلام شده است
