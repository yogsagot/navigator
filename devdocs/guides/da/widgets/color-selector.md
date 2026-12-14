<!-- source: 54ae5f94b021 -->
# ColorSelector

Et gitter på fire gange fire af pc'ens seksten farver, hvoraf én er valgt: Turbo Visions `TColorSelector`. Dens
partner `ColorDisplay` viser en prøve på tekst i de farver, der vælges. *Valg > Farver* i Navigator er bygget af dem.

![En vælger til forgrundsfarve og en til baggrundsfarve med en tekstprøve i det valgte par](../../en/widgets/shots/color-selector.svg)

## I markup

`color` er et indeks i `COLORS`, de seksten navne i attributbytens rækkefølge. Et `ColorDisplay`, der er bundet til
to vælgere, følger dem, når de ændrer sig:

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

## I Python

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

En vælger er tolv kolonner (fire celler à tre) gange fire rækker. `choose(index)` er det, en tast eller et klik gør;
`color` er `-1`, når det, kalderen har, ikke er nogen af de seksten, og så er ingen celle markeret.

## Egenskaber

| Widget | Egenskab | Standard | Hvad den er |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | Den valgte farves indeks i `COLORS`, eller `-1` for ingen. |
| `ColorDisplay` | `sample` | `Style()` | Den stil, prøven tegnes i. |
| `ColorDisplay` | `text` | `" Text "` | Det, der vises, gentaget hen over visningen (oversat). |

Farverne tegnes ved navn, så `blue` er det, terminalen eller en fastlåst palet tegner som blå. Et `ColorDisplay`
tager aldrig tastaturet.

## Taster

| Tast | Hvad den gør |
|---|---|
| Left, Right | Den forrige eller næste farve, rundt fra enden |
| Up, Down | En række op eller ned; ud over en kant videre til næste kolonne, så en tast, der holdes nede, går gennem alle farver |

Et klik vælger cellen under markøren; når musen holdes over en, vises farvens navn.

## Se også

- [`ColorSelector` i biblioteksreferencen](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [Stylesheets](../06-stylesheets.md)
