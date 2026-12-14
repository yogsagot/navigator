<!-- source: 54ae5f94b021 -->
# ColorSelector

Мрежа четири пута четири од шеснаест боја PC-ја, од којих је једна изабрана: Turbo Vision-ов `TColorSelector`.
Његов пратилац `ColorDisplay` приказује узорак текста у бојама које се бирају. *Опције > Боје* у Navigator-у је
направљено од њих.

![Бирач боје слова и бирач боје позадине са узорком текста у изабраном пару](../../en/widgets/shots/color-selector.svg)

## У означавању

`color` је индекс у `COLORS`, шеснаест имена поређаних као у бајту атрибута. `ColorDisplay` везан за два бирача
прати их док се мењају:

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

## У Python-у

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

Бирач је широк дванаест колона (четири ћелије по три) и висок четири реда. `choose(index)` је оно што ради тастер
или клик; `color` је `-1` када оно што позивалац држи није ниједна од шеснаест боја, и тада ниједна ћелија није
означена.

## Својства

| Виџет | Својство | Подразумевано | Шта је |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | Индекс изабране боје у `COLORS`, или `-1` ако није изабрана ниједна. |
| `ColorDisplay` | `sample` | `Style()` | Стил којим се узорак исцртава. |
| `ColorDisplay` | `text` | `" Text "` | Оно што се приказује, понављано преко целог приказа (преведено). |

Боје се исцртавају по имену, па је `blue` оно што терминал, или закачена палета, исцртава као плаво. `ColorDisplay`
никада не узима тастатуру.

## Тастери

| Тастер | Шта ради |
|---|---|
| Left, Right | Претходна или следећа боја, укруг |
| Up, Down | Ред горе или доле; преко ивице на следећу колону, па задржан тастер обилази све боје |

Клик бира ћелију испод показивача; када показивач стоји над ћелијом, приказује се име боје.

## Видети такође

- [`ColorSelector` у референтном приручнику библиотеке](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [Табеле стилова](../06-stylesheets.md)
