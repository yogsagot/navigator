<!-- source: 54ae5f94b021 -->
# ColorSelector

Neli korda neli ruudustik PC kuueteistkümnest värvist, millest üks on valitud: Turbo Visioni `TColorSelector`. Selle
paariline `ColorDisplay` näitab tekstinäidist valitavates värvides. Navigatori *Valikud > Värvid* on ehitatud
nendest.

![Esiplaani- ja taustavärvi valija ning tekstinäidis valitud värvipaaris](../../en/widgets/shots/color-selector.svg)

## Märgistuses

`color` on indeks loendis `COLORS`, kuusteist nime atribuudibaidi järjekorras. Kahe valijaga seotud `ColorDisplay`
järgib neid, kui need muutuvad:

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

## Pythonis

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

Valija on kaksteist veergu (neli kolmeveerulist lahtrit) korda neli rida. `choose(index)` on see, mida teeb klahv või
klõps; `color` on `-1`, kui kutsuja käes olev väärtus pole ükski kuueteistkümnest, ja siis pole ükski lahter märgitud.

## Omadused

| Vidin | Omadus | Vaikimisi | Mis see on |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | Valitud värvi indeks loendis `COLORS` või `-1`, kui värvi pole. |
| `ColorDisplay` | `sample` | `Style()` | Stiil, milles näidis joonistatakse. |
| `ColorDisplay` | `text` | `" Text "` | Mida näidatakse, korratuna üle kogu vaate (tõlgituna). |

Värvid joonistatakse nime järgi, nii et `blue` on see, mida terminal või kinnitatud palett siniseks joonistab.
`ColorDisplay` ei võta kunagi klaviatuuri.

## Klahvid

| Klahv | Mida see teeb |
|---|---|
| Left, Right | Eelmine või järgmine värv, servast ringiga ümber |
| Up, Down | Rida üles või alla; servast üle järgmisse veergu, nii et all hoitud klahv käib läbi kõik värvid |

Klõps valib kursori all oleva lahtri; hiirega lahtri kohal peatumine näitab värvi nime.

## Vaata ka

- [`ColorSelector` teegi teatmikus](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [Stiililehed](../06-stylesheets.md)
