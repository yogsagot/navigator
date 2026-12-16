<!-- source: 54ae5f94b021 -->
# ColorSelector

PC sešpadsmit kruosu režgs četri reiz četri, nu kurim vīna ir izavielāta: Turbo Vision `TColorSelector`. Juo puors `ColorDisplay` ruoda teksta paraugu izavielātuos kruosuos. Navigator *Īstatejumi > Kruosys* ir veiduots nu jim.

![Prīškšpluona i fona kruosu selektors ar teksta paraugu izavielātajā puorī](../../en/widgets/shots/color-selector.svg)

## Īzeimēšonā

`color` ir indekss `COLORS`, sešpadsmit nūsaukumūs atributa baita seceibā. `ColorDisplay`, pīsaisteits diviem selektorim, sekoj jim, kod jī maineis:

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

## Python kodā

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

Selektors ir divpadsmit kolonu (četrys šyuņys pa trejom) i četru rindu lels. `choose(index)` ir tys, kū dora tausteņs voi klikšķs; `color` ir `-1`, kod tys, kū tur izsaucējs, nav nivīna nu sešpadsmit, i tod nivīna šyuna nav atzeimāta.

## Eipašeibys

| Lūgreiks | Eipašeiba | Nūklusiejums | Kas tys ir |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | Izavielātuos kruosys indekss `COLORS`, voi `-1`, ka nivīnys. |
| `ColorDisplay` | `sample` | `Style()` | Stils, kurā zeimej paraugu. |
| `ColorDisplay` | `text` | `" Text "` | Kas ruodeits, atkuortuots pa vysu laukumu (puortulkuots). |

Kruosys zeimej piec vuorda, tuopēc `blue` ir tys, kū terminals voi nūsprausta paleta zeimej kai zylu. `ColorDisplay` nikod napajem tastaturu.

## Tausteni

| Tausteņs | Kū dora |
|---|---|
| Left, Right | Īprīkšejuo voi nuokamuo kruosa, nu gola atsagrīžūt suokumā |
| Up, Down | Rindu iz augšu voi iz zamu; puori molai iz nuokamū kolonu, tuopēc turāts tausteņs izīt cauri vysom kruosom |

Klikšķs izavielej šyunu zam ruodeituoja; kod ruodeituojs ir viers šyunys, ruodās kruosys nūsaukums.

## Verīs ari

- [`ColorSelector` bibliotekys rūkysgruomotā](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [Stilu lopys](../06-stylesheets.md)
