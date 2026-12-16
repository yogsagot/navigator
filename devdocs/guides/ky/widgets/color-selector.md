<!-- source: 54ae5f94b021 -->
# ColorSelector

PC'нин он алты түсүнөн турган, бирөө тандалган төрткө төрт тор: Turbo Vision'дун `TColorSelector` классы. Анын жубу `ColorDisplay` тандалып жаткан түстөрдөгү тексттин үлгүсүн көрсөтөт. Navigator'догу *Параметрлер > Түстөр* ушулардан курулган.

![Текст түсүн жана фон түсүн тандагычтар жана тандалган жуптагы тексттин үлгүсү](../../en/widgets/shots/color-selector.svg)

## Белгилөөдө

`color` — `COLORS` тизмесиндеги индекс; анда он алты ат атрибут байтынын тартибинде турат. Эки тандагычка байланыштырылган `ColorDisplay` алар өзгөргөн сайын аларды ээрчийт:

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

## Python'до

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

Тандагыч он эки мамыча (үч мамычадан төрт уяча) жана төрт сап. `choose(index)` баскыч же чыкылдатуу кылган нерсе; чакыруучудагы түс он алтынын бири да болбосо, `color` `-1` болот, анда эч бир уяча белгиленбейт.

## Касиеттер

| Виджет | Касиет | Демейки | Эмне |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | Тандалган түстүн `COLORS` ичиндеги индекси, же эч бири жок болсо `-1`. |
| `ColorDisplay` | `sample` | `Style()` | Үлгү тартылуучу стиль. |
| `ColorDisplay` | `text` | `" Text "` | Көрсөтүлгөн текст, көрүнүштүн туурасы боюнча кайталанат (которулат). |

Түстөр аты менен тартылат, ошондуктан `blue` терминал же бекитилген палитра көк деп тарткан түс болот. `ColorDisplay` эч качан клавиатураны албайт.

## Баскычтар

| Баскыч | Эмне кылат |
|---|---|
| Left, Right | Мурунку же кийинки түс, айланып |
| Up, Down | Бир сап өйдө же ылдый; четинен чыкса кийинки мамычага өтөт, ошондуктан басылып турган баскыч бардык түстөрдү кыдырат |

Чыкылдатуу көрсөткүчтүн астындагы уячаны тандайт; уячанын үстүнө келгенде түстүн аты көрүнөт.

## Ошондой эле караңыз

- [`ColorSelector` китепкананын маалымдамасында](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [Стилдер таблицалары](../06-stylesheets.md)
