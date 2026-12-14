<!-- source: 54ae5f94b021 -->
# ColorSelector

PC کے سولہ رنگوں کا چار بائی چار گرڈ، جن میں سے ایک چنا ہوا ہو: Turbo Vision کا `TColorSelector`۔ اس کا ساتھی `ColorDisplay` چنے جا رہے رنگوں میں متن کا ایک نمونہ دکھاتا ہے۔ Navigator میں *اختیارات > رنگ* انہی سے بنا ہے۔

![پیش منظر اور پس منظر کے رنگ چننے والے دو سلیکٹر، اور چنی گئی جوڑی میں متن کا ایک نمونہ](../../en/widgets/shots/color-selector.svg)

## مارک اپ میں

`color` ایک انڈیکس ہے `COLORS` میں، جو ایٹریبیوٹ بائٹ کی ترتیب میں سولہ نام ہیں۔ دو سلیکٹرز سے بائنڈ کیا گیا `ColorDisplay` ان کے بدلنے کے ساتھ ان کی پیروی کرتا ہے:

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

## Python میں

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

سلیکٹر بارہ کالم (تین تین کے چار خانے) اور چار قطاریں ہوتا ہے۔ `choose(index)` وہی ہے جو کوئی کلید یا کلک کرتا ہے؛ جب بلانے والے کے پاس سولہ میں سے کوئی رنگ نہ ہو تو `color` کی ویلیو `-1` ہوتی ہے، اور تب کوئی خانہ نشان زد نہیں ہوتا۔

## پراپرٹیز

| ویجٹ | پراپرٹی | ڈیفالٹ | یہ کیا ہے |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | `COLORS` میں چنے گئے رنگ کا انڈیکس، یا کوئی نہ ہو تو `-1`۔ |
| `ColorDisplay` | `sample` | `Style()` | وہ اسٹائل جس میں نمونہ ڈرا کیا جاتا ہے۔ |
| `ColorDisplay` | `text` | `" Text "` | جو دکھایا جاتا ہے، پورے ویو میں دہرایا ہوا (ترجمہ شدہ)۔ |

رنگ نام سے ڈرا کیے جاتے ہیں، اس لیے `blue` وہی ہے جو ٹرمینل، یا پن کی گئی پیلیٹ، نیلے کے لیے ڈرا کرے۔ `ColorDisplay` کبھی کی بورڈ نہیں لیتا۔

## کلیدیں

| کلید | یہ کیا کرتی ہے |
|---|---|
| Left, Right | پچھلا یا اگلا رنگ، آخر سے شروع پر واپس آتے ہوئے |
| Up, Down | ایک قطار اوپر یا نیچے؛ کنارے سے آگے اگلے کالم پر، اس لیے دبائی رکھی گئی کلید ہر رنگ سے گزرتی ہے |

کلک پوائنٹر کے نیچے والا خانہ چنتا ہے؛ کسی خانے پر ماؤس رکھنے سے رنگ کا نام دکھائی دیتا ہے۔

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `ColorSelector`](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md)، [Control](control.md)
- [اسٹائل شیٹس](../06-stylesheets.md)
