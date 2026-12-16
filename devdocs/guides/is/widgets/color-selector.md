<!-- source: 54ae5f94b021 -->
# ColorSelector

Fjórum sinnum fjórir reitir með sextán litum PC-tölvunnar, einn þeirra valinn: `TColorSelector` úr Turbo Vision.
Félagi hans, `ColorDisplay`, sýnir textasýni í litunum sem verið er að velja. *Valkostir > Litir* í Navigator er
byggt úr þeim.

![Litaveljari fyrir forgrunn og annar fyrir bakgrunn, með textasýni í valda litaparinu](../../en/widgets/shots/color-selector.svg)

## Í ívafi

`color` er vísir í `COLORS`, nöfnin sextán í röð eigindabætisins. `ColorDisplay` sem er bundinn við tvo veljara
fylgir þeim þegar þeir breytast:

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

## Í Python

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

Veljari er tólf dálkar (fjórir reitir með þremur hvor) sinnum fjórar línur. `choose(index)` er það sem lykill eða
smellur gerir; `color` er `-1` þegar það sem kallandinn heldur á er enginn af litunum sextán, og þá er enginn reitur
merktur.

## Eiginleikar

| Viðmótshluti | Eiginleiki | Sjálfgefið | Hvað hann er |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | Vísir valda litarins í `COLORS`, eða `-1` fyrir engan. |
| `ColorDisplay` | `sample` | `Style()` | Stíllinn sem sýnið er teiknað í. |
| `ColorDisplay` | `text` | `" Text "` | Það sem er sýnt, endurtekið þvert yfir svæðið (þýtt). |

Litirnir eru teiknaðir eftir nafni, svo að `blue` er hvað sem útstöðin, eða fest litaspjald, teiknar sem blátt.
`ColorDisplay` tekur aldrei lyklaborðið.

## Lyklar

| Lykill | Hvað hann gerir |
|---|---|
| Left, Right | Fyrri eða næsti litur, hringinn í kring |
| Up, Down | Línu upp eða niður; út af brún yfir á næsta dálk, svo að lykill sem haldið er niðri fer í gegnum alla litina |

Smellur velur reitinn undir músarbendlinum; þegar músin er yfir reit sést nafn litarins.

## Sjá einnig

- [`ColorSelector` í uppflettiriti forritasafns](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [Stílblöð](../06-stylesheets.md)
