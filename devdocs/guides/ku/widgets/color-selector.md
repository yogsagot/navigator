<!-- source: 54ae5f94b021 -->
# ColorSelector

Torek çar bi çar ji şanzdeh rengên PC-yê, yek ji wan hilbijartî: `TColorSelector`-a Turbo Vision-ê. Hevala wê
`ColorDisplay` nimûneyeke nivîsê bi rengên ku tên hilbijartin nîşan dide. *Vebijark > Reng* di Navigator de ji wan
hatiye avakirin.

![Hilbijêreke rengê pêşiyê û yeke rengê paşiyê bi nimûneyeke nivîsê bi cotê hilbijartî](../../en/widgets/shots/color-selector.svg)

## Di nîşankirinê de

`color` îndekseke nav `COLORS` e, şanzdeh nav bi rêza baytê atrîbutê. `ColorDisplay`-eke ku bi du hilbijêran ve
girêdayî ye, dema ew diguherin li pey wan diçe:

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

## Di Python-ê de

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

Hilbijêrek diwanzdeh stûn (çar şaneyên sê stûnî) bi çar rêzan e. `choose(index)` ew e ku bişkojkek an tikandinek
dike; `color` `-1` e gava ya ku bangker digire ne yek ji şanzdehan be, û hingê tu şane nayê nîşankirin.

## Taybetmendî

| Widget | Taybetmendî | Pêşdanasîn | Çi ye |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | Îndeksa rengê hilbijartî di `COLORS` de, an `-1` ji bo tunebûnê. |
| `ColorDisplay` | `sample` | `Style()` | Şêwaza ku nimûne pê tê xêz kirin. |
| `ColorDisplay` | `text` | `" Text "` | Ya ku tê nîşandan, li seranserê dîmenê dubare dibe (wergerandî). |

Reng bi navê xwe tên xêz kirin, ji ber vê yekê `blue` ew e ku termînal, an paleteke sabîtkirî, ji bo şîn xêz dike.
`ColorDisplay` qet klavyeyê nagire.

## Bişkojk

| Bişkojk | Çi dike |
|---|---|
| Left, Right | Rengê berê an yê din, li dawiyê vedigere serî |
| Up, Down | Rêzekê ber bi jor an jêr; ji qeraxekê derbasî stûna din dibe, ji ber vê yekê bişkojkeke girtî di hemû rengan re derbas dibe |

Tikandinek şaneya di bin nîşankerê mişkê de hildibijêre; rawestana li ser yekê navê rengê nîşan dide.

## Binêre jî

- [`ColorSelector` di referansa pirtûkxaneyê de](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [Pelên şêwazan](../06-stylesheets.md)
