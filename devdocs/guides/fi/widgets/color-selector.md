<!-- source: 54ae5f94b021 -->
# ColorSelector

PC:n kuudentoista värin neljä kertaa neljä -ruudukko, josta yksi on valittuna: Turbo Visionin `TColorSelector`. Sen
pari `ColorDisplay` näyttää tekstinäytteen valittavissa väreissä. Navigatorin *Valinnat > Värit* on rakennettu
niistä.

![Edustavärin ja taustavärin valitsimet sekä tekstinäyte valitussa väriparissa](../../en/widgets/shots/color-selector.svg)

## Merkintäkielellä

`color` on indeksi `COLORS`-luetteloon, kuuteentoista nimeen attribuuttitavun järjestyksessä. Kahteen valitsimeen
sidottu `ColorDisplay` seuraa niitä niiden muuttuessa:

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

## Pythonilla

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

Valitsin on kaksitoista saraketta (neljä kolmen sarakkeen solua) kertaa neljä riviä. `choose(index)` on se, mitä
näppäin tai napsautus tekee; `color` on `-1`, kun kutsujan väri ei ole mikään kuudestatoista, eikä mitään solua
silloin merkitä.

## Ominaisuudet

| Widget | Ominaisuus | Oletus | Mikä se on |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | Valitun värin indeksi `COLORS`-luettelossa, tai `-1`, jos ei mitään. |
| `ColorDisplay` | `sample` | `Style()` | Tyyli, jolla näyte piirretään. |
| `ColorDisplay` | `text` | `" Text "` | Mitä näytetään, toistettuna näkymän poikki (käännettynä). |

Värit piirretään nimeltä, joten `blue` on mitä tahansa, mitä pääte tai kiinnitetty paletti piirtää siniseksi.
`ColorDisplay` ei koskaan ota näppäimistöä.

## Näppäimet

| Näppäin | Mitä se tekee |
|---|---|
| Left, Right | Edellinen tai seuraava väri, reunalta alkuun |
| Up, Down | Rivi ylös tai alas; reunan yli seuraavaan sarakkeeseen, joten pohjassa pidetty näppäin käy läpi kaikki värit |

Napsautus valitsee osoittimen alla olevan solun; solun päällä viipyminen näyttää värin nimen.

## Katso myös

- [`ColorSelector` kirjastoviitteessä](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [Tyylitiedostot](../06-stylesheets.md)
