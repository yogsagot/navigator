<!-- source: 54ae5f94b021 -->
# ColorSelector

PC-ի տասնվեց գույների չորսը չորսի ցանց, որոնցից մեկն ընտրված է. Turbo Vision-ի `TColorSelector` դասը։ Նրա զույգը՝ `ColorDisplay`-ը, ցույց է տալիս տեքստի նմուշ ընտրվող գույներով։ Navigator-ում *Ընտրանքներ > Գույներ*-ը կառուցված է դրանցից։

![Տառի և ֆոնի գույնի ընտրիչներ՝ ընտրված զույգով տեքստի նմուշով](../../en/widgets/shots/color-selector.svg)

## Նշագրման մեջ

`color`-ը ինդեքս է `COLORS`-ում՝ տասնվեց անուններ ատրիբուտի բայթի կարգով։ Երկու ընտրիչի կապված `ColorDisplay`-ը հետևում է դրանց, երբ դրանք փոխվում են.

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

## Python-ում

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

Ընտրիչը տասներկու սյունակ է (երեքական սյունակի չորս բջիջ) չորս տողի վրա։ `choose(index)`-ն այն է, ինչ անում է ստեղնը կամ սեղմումը. `color`-ը `-1` է, երբ կանչողի ունեցածը տասնվեցից ոչ մեկը չէ, և այդ դեպքում ոչ մի բջիջ նշված չէ։

## Հատկություններ

| Վիջեթ | Հատկություն | Լռելյայն | Ինչ է այն |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | Ընտրված գույնի ինդեքսը `COLORS`-ում, կամ `-1`՝ ոչ մեկի համար։ |
| `ColorDisplay` | `sample` | `Style()` | Ոճը, որով նկարվում է նմուշը։ |
| `ColorDisplay` | `text` | `" Text "` | Ինչ է ցույց տրվում՝ կրկնված ամբողջ տեսքով մեկ (թարգմանված)։ |

Գույները նկարվում են անունով, ուստի `blue`-ն այն է, ինչ տերմինալը կամ ամրագրված պալիտրան նկարում է որպես կապույտ։ `ColorDisplay`-ը երբեք ստեղնաշարը չի վերցնում։

## Ստեղներ

| Ստեղն | Ինչ է անում |
|---|---|
| Left, Right | Նախորդ կամ հաջորդ գույնը՝ շրջանաձև |
| Up, Down | Մեկ տող վեր կամ վար. եզրից դուրս՝ հաջորդ սյունակ, այնպես որ պահված ստեղնն անցնում է բոլոր գույներով |

Սեղմումն ընտրում է ցուցիչի տակի բջիջը. ցուցիչը բջջի վրա պահելիս երևում է գույնի անունը։

## Տե՛ս նաև

- [`ColorSelector` գրադարանի տեղեկատուում](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [Ոճերի աղյուսակներ](../06-stylesheets.md)
