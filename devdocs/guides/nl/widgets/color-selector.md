<!-- source: 54ae5f94b021 -->
# ColorSelector

Een raster van vier bij vier met de zestien kleuren van de pc, waarvan er één gekozen is: Turbo Vision's
`TColorSelector`. Zijn partner `ColorDisplay` toont een voorbeeld van tekst in de kleuren die gekozen worden.
*Opties > Kleuren* in Navigator is ermee gebouwd.

![Een selector voor de voorgrond- en een voor de achtergrondkleur, met een voorbeeld van tekst in het gekozen paar](../../en/widgets/shots/color-selector.svg)

## In opmaak

`color` is een index in `COLORS`, de zestien namen in de volgorde van de attribuutbyte. Een `ColorDisplay` die aan
twee selectors gebonden is, volgt ze terwijl ze veranderen:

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

## In Python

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

Een selector is twaalf kolommen (vier cellen van drie) bij vier rijen. `choose(index)` is wat een toets of een klik
doet; `color` is `-1` wanneer wat de aanroeper heeft geen van de zestien is, en dan is er geen cel gemarkeerd.

## Eigenschappen

| Widget | Eigenschap | Standaard | Wat het is |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | De index van de gekozen kleur in `COLORS`, of `-1` voor geen. |
| `ColorDisplay` | `sample` | `Style()` | De stijl waarin het voorbeeld getekend wordt. |
| `ColorDisplay` | `text` | `" Text "` | Wat getoond wordt, herhaald over de hele weergave (vertaald). |

De kleuren worden bij naam getekend, dus `blue` is wat de terminal, of een vastgezet palet, voor blauw tekent. Een
`ColorDisplay` neemt nooit het toetsenbord.

## Toetsen

| Toets | Wat het doet |
|---|---|
| Left, Right | De vorige of volgende kleur, rondlopend |
| Up, Down | Een rij omhoog of omlaag; over een rand naar de volgende kolom, zodat een vastgehouden toets elke kleur langsgaat |

Een klik kiest de cel onder de aanwijzer; erboven zweven toont de naam van de kleur.

## Zie ook

- [`ColorSelector` in de bibliotheekreferentie](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [Stylesheets](../06-stylesheets.md)
