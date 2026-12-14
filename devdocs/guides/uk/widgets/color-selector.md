<!-- source: 54ae5f94b021 -->
# ColorSelector

Сітка чотири на чотири з шістнадцяти кольорів PC, один із яких вибрано: `TColorSelector` з Turbo Vision. Його партнер `ColorDisplay` показує зразок тексту в кольорах, що вибираються. З них побудовано *Параметри > Кольори* в Navigator.

![Селектор кольору тексту й селектор кольору тла зі зразком тексту у вибраній парі](../../en/widgets/shots/color-selector.svg)

## У розмітці

`color` — це індекс у `COLORS`, шістнадцяти назвах у порядку байта атрибутів. `ColorDisplay`, прив'язаний до двох селекторів, стежить за ними, коли вони змінюються:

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

## У Python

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

Селектор має розмір дванадцять колонок (чотири клітинки по три) на чотири рядки. `choose(index)` — це те, що робить клавіша або клацання; `color` дорівнює `-1`, коли те, що має код, що викликає, не є жодним із шістнадцяти кольорів, і тоді жодна клітинка не позначена.

## Властивості

| Віджет | Властивість | Типово | Що це |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | Індекс вибраного кольору в `COLORS` або `-1`, якщо жодного. |
| `ColorDisplay` | `sample` | `Style()` | Стиль, яким малюється зразок. |
| `ColorDisplay` | `text` | `" Text "` | Що показується, повторюючись по всій ширині (перекладається). |

Кольори малюються за назвою, тож `blue` — це те, що термінал або закріплена палітра малює як синій. `ColorDisplay` ніколи не отримує клавіатуру.

## Клавіші

| Клавіша | Що робить |
|---|---|
| Left, Right | Попередній або наступний колір, по колу |
| Up, Down | На рядок вище чи нижче; за краєм — на наступну колонку, тож утримувана клавіша проходить усі кольори |

Клацання вибирає клітинку під вказівником; наведення на неї показує назву кольору.

## Див. також

- [`ColorSelector` у довіднику бібліотеки](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [Таблиці стилів](../06-stylesheets.md)
