<!-- source: 54ae5f94b021 -->
# ColorSelector

شبكة أربعة في أربعة من ألوان الحاسوب الشخصي الستة عشر، يُختار أحدها: `TColorSelector` من Turbo Vision. ورفيقه `ColorDisplay` يعرض عيّنة من النص بالألوان التي يجري اختيارها. *خيارات > الألوان* في Navigator مبنيّ منهما.

![محدِّد للون الأمامي وآخر للون الخلفية مع عيّنة من النص بالزوج المختار](../../en/widgets/shots/color-selector.svg)

## في الترميز

`color` فهرس في `COLORS`، الأسماء الستة عشر بترتيب بايت السمات. و`ColorDisplay` المربوط بمحدِّدين يتبعهما كلما تغيّرا:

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

## في Python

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

المحدِّد اثنا عشر عمودا (أربع خانات من ثلاثة) في أربعة صفوف. `choose(index)` هو ما يفعله المفتاح أو النقرة؛ و`color` يساوي `-1` حين لا يكون ما يحمله المستدعي واحدا من الستة عشر، وعندئذ لا تُعلَّم أي خانة.

## الخصائص

| الويدجت | الخاصية | القيمة الافتراضية | ما هي |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | فهرس اللون المختار في `COLORS`، أو `-1` إن لم يكن أي لون. |
| `ColorDisplay` | `sample` | `Style()` | النمط الذي تُرسم به العيّنة. |
| `ColorDisplay` | `text` | `" Text "` | ما يُعرض، مكررا على عرض المنظر (مترجَم). |

تُرسم الألوان بأسمائها، فـ `blue` هو ما ترسمه الطرفية، أو لوحة ألوان مثبَّتة، للأزرق. ولا يأخذ `ColorDisplay` لوحة المفاتيح أبدا.

## المفاتيح

| المفتاح | ما يفعله |
|---|---|
| Left، Right | اللون السابق أو التالي، مع الالتفاف |
| Up، Down | صف إلى أعلى أو أسفل؛ وعند تجاوز حافة ينتقل إلى العمود التالي، فالمفتاح المضغوط باستمرار يمر على كل الألوان |

النقرة تختار الخانة التي تحت المؤشر؛ والتحويم فوق إحداها يُظهر اسم اللون.

## انظر أيضا

- [`ColorSelector` في مرجع المكتبة](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md)، [Control](control.md)
- [أوراق الأنماط](../06-stylesheets.md)
