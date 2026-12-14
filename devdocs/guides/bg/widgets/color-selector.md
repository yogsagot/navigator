<!-- source: 54ae5f94b021 -->
# ColorSelector

Решетка четири на четири от шестнайсетте цвята на PC, един от които е избран: `TColorSelector` на Turbo Vision.
Партньорът му `ColorDisplay` показва образец от текст в избираните цветове. *Опции > Цветове* в Navigator е изградено
от тях.

![Селектор за цвят на текста и селектор за цвят на фона с образец от текст в избраната двойка](../../en/widgets/shots/color-selector.svg)

## В маркирането

`color` е индекс в `COLORS`, шестнайсетте имена в реда на байта на атрибута. `ColorDisplay`, обвързан с два
селектора, ги следва, докато се променят:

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

## В Python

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

Селекторът е дванайсет колони (четири клетки по три) на четири реда. `choose(index)` е онова, което прави клавиш или
щракване; `color` е `-1`, когато онова, което държи извикващият, не е нито един от шестнайсетте, и тогава никоя клетка
не е отбелязана.

## Свойства

| Уиджет | Свойство | По подразбиране | Какво е |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | Индексът на избрания цвят в `COLORS` или `-1` за никакъв. |
| `ColorDisplay` | `sample` | `Style()` | Стилът, в който се рисува образецът. |
| `ColorDisplay` | `text` | `" Text "` | Какво се показва, повторено по ширината на изгледа (преведено). |

Цветовете се рисуват по име, така че `blue` е онова, което терминалът или фиксираната палитра рисува за синьо.
`ColorDisplay` никога не взема клавиатурата.

## Клавиши

| Клавиш | Какво прави |
|---|---|
| Left, Right | Предишният или следващият цвят, с преминаване от края към началото |
| Up, Down | Ред нагоре или надолу; от ръба към следващата колона, така че задържан клавиш обхожда всички цветове |

Щракването избира клетката под показалеца на мишката; посочването на клетка показва името на цвета.

## Вижте също

- [`ColorSelector` в справочника на библиотеката](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [Стилови листове](../06-stylesheets.md)
