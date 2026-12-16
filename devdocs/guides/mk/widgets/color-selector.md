<!-- source: 54ae5f94b021 -->
# ColorSelector

Мрежа четири на четири од шеснаесетте бои на PC, од кои едната е избрана: `TColorSelector` на Turbo Vision. Неговиот
партнер `ColorDisplay` прикажува примерок текст во боите што се избираат. *Опции > Бои* во Navigator е изградено
од нив.

![Избирач на бојата на текстот и избирач на бојата на позадината, со примерок текст во избраниот пар](../../en/widgets/shots/color-selector.svg)

## Во јазикот за означување

`color` е индекс во `COLORS`, шеснаесетте имиња по редоследот на бајтот за атрибути. `ColorDisplay` врзан за два
избирачи ги следи додека се менуваат:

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

## Во Python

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

Избирачот е широк дванаесет колони (четири ќелии од по три) и висок четири реда. `choose(index)` е она што го прави
тастер или клик; `color` е `-1` кога она што го има повикувачот не е ниедна од шеснаесетте, и тогаш ниедна ќелија не
е означена.

## Својства

| Виџет | Својство | Основно | Што е |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | Индексот на избраната боја во `COLORS`, или `-1` за ниедна. |
| `ColorDisplay` | `sample` | `Style()` | Стилот во кој се црта примерокот. |
| `ColorDisplay` | `text` | `" Text "` | Она што се прикажува, повторено низ целиот приказ (преведено). |

Боите се цртаат по име, па `blue` е она што терминалот, или фиксирана палета, го црта за сина. `ColorDisplay`
никогаш не ја зема тастатурата.

## Тастери

| Тастер | Што прави |
|---|---|
| Left, Right | Претходната или следната боја, со враќање на почетокот |
| Up, Down | Ред нагоре или надолу; преку работ на следната колона, па држениот тастер минува низ секоја боја |

Клик ја избира ќелијата под покажувачот; задржувањето над некоја го прикажува името на бојата.

## Видете исто така

- [`ColorSelector` во референцата за библиотеката](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [Листови со стилови](../06-stylesheets.md)
