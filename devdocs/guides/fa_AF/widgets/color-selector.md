<!-- source: 54ae5f94b021 -->
# ColorSelector

شبکه‌ای چهار در چهار از شانزده رنگ PC، که یکی از آن‌ها انتخاب شده است: `TColorSelector` از Turbo Vision. همراهش،
`ColorDisplay`، نمونه‌ای از متن را با رنگ‌هایی که انتخاب می‌شوند نشان می‌دهد. *گزینه‌ها > رنگ‌ها* در Navigator از
این دو ساخته شده است.

![یک گزینشگر رنگ پیش‌زمینه و یک گزینشگر رنگ پس‌زمینه با نمونه‌ای از متن در جفت انتخاب‌شده](../../en/widgets/shots/color-selector.svg)

## در نشانه‌گذاری

`color` اندیسی در `COLORS` است، شانزده نام به ترتیب بایت صفت (attribute). یک `ColorDisplay` که به دو گزینشگر پیوند
داده شده، با تغییر آن‌ها از آن‌ها پیروی می‌کند:

```nml
from navkit.style import Style
from navkit.stylesheet import COLOR_NAMES
from navml.widgets.dialog.color_selector import COLORS, ColorDisplay, ColorSelector
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label

#: Pick a pair of colours.
ColoursDialog(Dialog):
    modal_width: 36
    modal_height: 14
    title: "Colours"

    Label:
        x: 2
        y: 2
        width: 12
        text: "~F~oreground"
        link: fore

    ColorSelector:
        id: fore
        x: 2
        y: 3
        width: 12
        height: 4
        color: 14

    Label:
        x: 18
        y: 2
        width: 12
        text: "~B~ackground"
        link: back

    ColorSelector:
        id: back
        x: 18
        y: 3
        width: 12
        height: 4
        color: 1

    ColorDisplay:
        x: 2
        y: 8
        width: 28
        height: 1
        sample: Style(fg=COLOR_NAMES[COLORS[max(0, fore.color)]], bg=COLOR_NAMES[COLORS[max(0, back.color)]])
```

## در Python

<!-- shot: 42x16 -->
```python
from navkit.reactive import bind
from navkit.style import Style
from navkit.stylesheet import COLOR_NAMES
from navml.widgets.dialog.color_selector import COLORS, ColorDisplay, ColorSelector
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Colours", modal_width=36, modal_height=14)
    fore = ColorSelector(parent=dialog, x=2, y=3, width=12, height=4, color=COLORS.index("yellow"))
    back = ColorSelector(parent=dialog, x=18, y=3, width=12, height=4, color=COLORS.index("blue"))
    Label(parent=dialog, x=2, y=2, width=12, text="~F~oreground", link=fore)
    Label(parent=dialog, x=18, y=2, width=12, text="~B~ackground", link=back)
    sample = ColorDisplay(parent=dialog, x=2, y=8, width=28, height=1)
    sample.sample = bind(lambda _: Style(fg=COLOR_NAMES[COLORS[max(0, fore.color)]],
                                          bg=COLOR_NAMES[COLORS[max(0, back.color)]]))
    return dialog
```

یک گزینشگر دوازده ستون (چهار خانهٔ سه‌ستونی) در چهار ردیف است. `choose(index)` همان کاری است که یک کلید یا کلیک
می‌کند؛ `color` وقتی `-1` است که آنچه فراخواننده در دست دارد هیچ‌یک از شانزده رنگ نباشد، و آن‌گاه هیچ خانه‌ای علامت
نمی‌خورد.

## ویژگی‌ها

| ویجت | ویژگی | پیش‌فرض | چیست |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | اندیس رنگ انتخاب‌شده در `COLORS`، یا `-1` برای هیچ. |
| `ColorDisplay` | `sample` | `Style()` | سبکی که نمونه با آن رسم می‌شود. |
| `ColorDisplay` | `text` | `" Text "` | آنچه نشان داده می‌شود، تکرارشده در سراسر نما (ترجمه‌شده). |

رنگ‌ها به نام رسم می‌شوند، پس `blue` همان است که ترمینال، یا یک پالت ثابت‌شده، برای آبی رسم می‌کند. یک
`ColorDisplay` هرگز صفحه‌کلید را نمی‌گیرد.

## کلیدها

| کلید | کار آن |
|---|---|
| Left، Right | رنگ قبلی یا بعدی، با چرخش از آخر به اول |
| Up، Down | یک ردیف بالا یا پایین؛ از لبه به ستون بعدی، پس کلیدِ نگه‌داشته‌شده از همهٔ رنگ‌ها می‌گذرد |

کلیک خانهٔ زیر اشاره‌گر را انتخاب می‌کند؛ نگه داشتن موس روی یک خانه نام رنگ را نشان می‌دهد.

## همچنین ببینید

- [`ColorSelector` در مرجع کتابخانه](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md)، [Control](control.md)
- [برگه‌های سبک](../06-stylesheets.md)
