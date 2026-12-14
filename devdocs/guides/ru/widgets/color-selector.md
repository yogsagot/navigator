<!-- source: 54ae5f94b021 -->
# ColorSelector

Сетка четыре на четыре из шестнадцати цветов PC, один из которых выбран: `TColorSelector` из Turbo Vision. Его
напарник `ColorDisplay` показывает образец текста в выбираемых цветах. Из них построен пункт *Настройки > Цвета* в
Navigator.

![Селекторы цвета текста и цвета фона с образцом текста в выбранной паре](../../en/widgets/shots/color-selector.svg)

## В разметке

`color` — это индекс в `COLORS`, шестнадцати именах в порядке байта атрибутов. `ColorDisplay`, привязанный к двум
селекторам, следует за ними, когда они меняются:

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

## На Python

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

Селектор — это двенадцать столбцов (четыре ячейки по три) на четыре строки. `choose(index)` — это то, что делают
клавиша или щелчок; `color` равен `-1`, когда то, что есть у вызывающего кода, не входит в шестнадцать, и тогда ни одна
ячейка не отмечена.

## Свойства

| Виджет | Свойство | По умолчанию | Что это |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | Индекс выбранного цвета в `COLORS` или `-1`, если не выбран никакой. |
| `ColorDisplay` | `sample` | `Style()` | Стиль, которым рисуется образец. |
| `ColorDisplay` | `text` | `" Text "` | Что показывается, повторяясь по всему виду (переводится). |

Цвета рисуются по имени, так что `blue` — это то, что терминал или закреплённая палитра рисует как синий.
`ColorDisplay` никогда не принимает клавиатуру.

## Клавиши

| Клавиша | Что делает |
|---|---|
| Left, Right | Предыдущий или следующий цвет, по кругу |
| Up, Down | На строку вверх или вниз; за краем — на следующий столбец, так что удерживаемая клавиша обходит все цвета |

Щелчок выбирает ячейку под указателем; при наведении на ячейку показывается имя цвета.

## См. также

- [`ColorSelector` в справочнике по библиотеке](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [Таблицы стилей](../06-stylesheets.md)
