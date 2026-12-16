<!-- source: 54ae5f94b021 -->
# ColorSelector

PCaren hamasei koloreen lau bider lauko sareta, haietako bat aukeratuta: Turbo Vision-en `TColorSelector`. Haren bikotekide `ColorDisplay` widgetak aukeratzen ari diren koloreetan testu-lagin bat erakusten du. Navigator-en *Aukerak > Koloreak* haiekin eraikita dago.

![Aurreko planoko eta atzeko planoko kolore-hautatzaile bat, aukeratutako bikotean testu-lagin batekin](../../en/widgets/shots/color-selector.svg)

## Markaketan

`color` `COLORS` zerrendako indize bat da, atributu-bytearen ordenako hamasei izenena. Bi hautatzaileri lotutako `ColorDisplay` batek haiei jarraitzen die aldatu ahala:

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

## Pythonen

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

Hautatzaile batek hamabi zutabe (hiruko lau gelaxka) eta lau errenkada ditu. `choose(index)` da tekla batek edo klik batek egiten duena; `color` `-1` da deitzaileak duena hamaseietako bat ere ez denean, eta orduan ez da gelaxkarik markatzen.

## Propietateak

| Widgeta | Propietatea | Lehenetsia | Zer den |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | Aukeratutako kolorearen indizea `COLORS` zerrendan, edo `-1` bat ere ez bada. |
| `ColorDisplay` | `sample` | `Style()` | Lagina marrazteko estiloa. |
| `ColorDisplay` | `text` | `" Text "` | Erakusten dena, ikuspegian zehar errepikatua (itzulia). |

Koloreak izenez margotzen dira, beraz `blue` terminalak, edo finkatutako paleta batek, urdinerako marrazten duena da. `ColorDisplay` batek ez du inoiz teklatua hartzen.

## Teklak

| Tekla | Zer egiten duen |
|---|---|
| Left, Right | Aurreko edo hurrengo kolorea, bueltaka |
| Up, Down | Errenkada bat gora edo behera; ertz batetik ateratzean hurrengo zutabera, beraz eutsitako tekla batek kolore guztiak igarotzen ditu |

Klik batek erakuslearen azpiko gelaxka aukeratzen du; baten gainean egoteak kolorearen izena erakusten du.

## Ikusi hauek ere

- [`ColorSelector` liburutegiaren erreferentzian](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [Estilo-orriak](../06-stylesheets.md)
