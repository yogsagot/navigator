<!-- source: 54ae5f94b021 -->
# ColorSelector

Сетка чатыры на чатыры з шаснаццаці колераў PC, адзін з якіх выбраны: `TColorSelector` з Turbo Vision. Яго партнёр
`ColorDisplay` паказвае ўзор тэксту ў колерах, якія выбіраюцца. *Параметры > Колеры* ў Navigator пабудаваны з іх.

![Селектар колеру тэксту і селектар колеру фону з узорам тэксту ў выбранай пары](../../en/widgets/shots/color-selector.svg)

## У разметцы

`color` — гэта індэкс у `COLORS`, шаснаццаці імёнах у парадку байта атрыбутаў. `ColorDisplay`, прывязаны да двух
селектараў, ідзе за імі, калі яны мяняюцца:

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

Селектар займае дванаццаць слупкоў (чатыры клеткі па тры) на чатыры радкі. `choose(index)` — тое, што робіць клавіша
або пстрычка; `color` роўны `-1`, калі тое, што мае код, які выклікае, не з'яўляецца ніводным з шаснаццаці колераў, і
тады ніякая клетка не пазначана.

## Уласцівасці

| Віджэт | Уласцівасць | Па змаўчанні | Што гэта |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | Індэкс выбранага колеру ў `COLORS` або `-1`, калі ніякі. |
| `ColorDisplay` | `sample` | `Style()` | Стыль, якім малюецца ўзор. |
| `ColorDisplay` | `text` | `" Text "` | Тое, што паказваецца, паўторанае ўпоперак віджэта (перакладаецца). |

Колеры малююцца па імені, таму `blue` — гэта тое, што тэрмінал або замацаваная палітра малюе як сіні. `ColorDisplay`
ніколі не бярэ клавіятуру.

## Клавішы

| Клавіша | Што яна робіць |
|---|---|
| Left, Right | Папярэдні або наступны колер, па крузе |
| Up, Down | На радок вышэй або ніжэй; за краем — на наступны слупок, так што ўтрыманая клавіша абыходзіць усе колеры |

Пстрычка выбірае клетку пад паказальнікам; калі навесці на клетку, паказваецца імя колеру.

## Глядзіце таксама

- [`ColorSelector` у даведніку па бібліятэцы](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [Табліцы стыляў](../06-stylesheets.md)
