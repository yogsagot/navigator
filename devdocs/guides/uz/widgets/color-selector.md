<!-- source: 54ae5f94b021 -->
# ColorSelector

Shaxsiy kompyuterning oʻn olti rangidan iborat, ulardan biri tanlangan toʻrtga toʻrt panjara: Turbo Vision dagi
`TColorSelector`. Uning sherigi `ColorDisplay` tanlanayotgan ranglarda matn namunasini koʻrsatadi. Navigator dagi
Parametrlar > Ranglar ulardan qurilgan.

![Matn rangi va fon rangi selektorlari hamda tanlangan juftlikdagi matn namunasi](../../en/widgets/shots/color-selector.svg)

## Belgilashda

`color` -- `COLORS` dagi indeks; `COLORS` -- atribut baytidagi tartibda oʻn olti nom. Ikki selektorga bogʻlangan
`ColorDisplay` ular oʻzgarganda ularga ergashadi:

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

## Python da

<!-- shot: 42x16 -->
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

Selektor oʻn ikki ustun (uch ustunli toʻrtta katak) va toʻrt qatordan iborat. `choose(index)` -- tugma yoki bosish
bajaradigan amal; chaqiruvchidagi rang oʻn oltitadan hech biri boʻlmasa, `color` `-1` boʻladi va hech bir katak
belgilanmaydi.

## Xususiyatlar

| Vidjet | Xususiyat | Standart | Nima u |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | Tanlangan rangning `COLORS` dagi indeksi yoki hech biri boʻlmasa `-1`. |
| `ColorDisplay` | `sample` | `Style()` | Namuna chiziladigan uslub. |
| `ColorDisplay` | `text` | `" Text "` | Koʻrsatiladigan matn, koʻrinish boʻylab takrorlanadi (tarjima qilinadi). |

Ranglar nomi bilan chiziladi, shuning uchun `blue` terminal yoki qotirilgan palitra koʻk uchun nima chizsa, shu
boʻladi. `ColorDisplay` hech qachon klaviaturani olmaydi.

## Tugmalar

| Tugma | Nima qiladi |
|---|---|
| Left, Right | Oldingi yoki keyingi rang, oxiridan boshiga aylanib |
| Up, Down | Bir qator yuqoriga yoki pastga; chetdan keyingi ustunga, shuning uchun bosib turilgan tugma har bir rangni aylanib chiqadi |

Bosish koʻrsatkich ostidagi katakni tanlaydi; katak ustida turish rangning nomini koʻrsatadi.

## Shuningdek qarang

- [`ColorSelector` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [Uslublar jadvallari](../06-stylesheets.md)
