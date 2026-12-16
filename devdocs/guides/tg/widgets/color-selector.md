<!-- source: 54ae5f94b021 -->
# ColorSelector

Шабакаи чор ба чор аз шонздаҳ ранги PC, ки яке аз онҳо интихоб шудааст: `TColorSelector`-и Turbo Vision. Шарики он
`ColorDisplay` намунаи матнро бо рангҳое, ки интихоб мешаванд, нишон медиҳад. *Параметрҳо > Рангҳо* дар Navigator аз
онҳо сохта шудааст.

![Интихобкунандаи ранги матн ва ранги замина бо намунаи матн дар ҷуфти интихобшуда](../../en/widgets/shots/color-selector.svg)

## Дар нишонагузорӣ

`color` индекс дар `COLORS` аст, яъне шонздаҳ ном бо тартиби байти атрибут. `ColorDisplay`, ки ба ду интихобкунанда
пайваст аст, ҳангоми тағйир ёфтани онҳо аз паи онҳо меравад:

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

## Дар Python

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

Интихобкунанда дувоздаҳ сутун (чор ҳуҷайраи сесутуна) дар чор сатр аст. `choose(index)` он аст, ки тугма ё зер кардан
мекунад; `color` вақте `-1` аст, ки он чи даъваткунанда дорад, ҳеҷ кадоме аз шонздаҳ нест, ва он гоҳ ҳеҷ ҳуҷайра
нишона намегирад.

## Хосиятҳо

| Виҷет | Хосият | Пешфарз | Чист |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | Индекси ранги интихобшуда дар `COLORS` ё `-1`, агар ҳеҷ кадом набошад. |
| `ColorDisplay` | `sample` | `Style()` | Услубе, ки намуна бо он кашида мешавад. |
| `ColorDisplay` | `text` | `" Text "` | Он чи нишон дода мешавад, дар тамоми паҳнои виҷет такроршуда (тарҷума мешавад). |

Рангҳо бо номашон кашида мешаванд, бинобар ин `blue` ҳамон аст, ки терминал ё палитраи собиткардашуда ҳамчун кабуд
мекашад. `ColorDisplay` ҳеҷ гоҳ клавиатураро намегирад.

## Тугмаҳо

| Тугма | Чӣ мекунад |
|---|---|
| Left, Right | Ранги қаблӣ ё навбатӣ, бо гузариш аз охир ба аввал |
| Up, Down | Як сатр боло ё поён; аз канор ба сутуни навбатӣ мегузарад, бинобар ин тугмаи нигоҳдошта ҳамаи рангҳоро тай мекунад |

Зер кардан ҳуҷайраи зери нишондиҳандаро интихоб мекунад; нигоҳ доштани муш болои ҳуҷайра номи рангро нишон медиҳад.

## Инчунин нигаред

- [`ColorSelector` дар маълумотномаи китобхона](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [Ҷадвалҳои услубҳо](../06-stylesheets.md)
