<!-- source: 54ae5f94b021 -->
# ColorSelector

Četri reiz četri režģis ar datora sešpadsmit krāsām, no kurām viena izvēlēta: Turbo Vision `TColorSelector`. Tā
pāris `ColorDisplay` rāda teksta paraugu izvēlētajās krāsās. No tiem ir veidots Navigator *Iestatījumi > Krāsas*.

![Priekšplāna un fona krāsu atlasītājs ar teksta paraugu izvēlētajā krāsu pārī](../../en/widgets/shots/color-selector.svg)

## Iezīmēšanā

`color` ir indekss sarakstā `COLORS` -- sešpadsmit nosaukumi atribūta baita secībā. `ColorDisplay`, kas piesaistīts
diviem atlasītājiem, seko tiem, tiem mainoties:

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

Atlasītājs ir divpadsmit kolonnu (četras šūnas pa trim) un četras rindas. `choose(index)` ir tas, ko dara taustiņš
vai klikšķis; `color` ir `-1`, ja izsaucēja krāsa nav neviena no sešpadsmit, un tad neviena šūna nav iezīmēta.

## Īpašības

| Logrīks | Īpašība | Noklusējums | Kas tā ir |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | Izvēlētās krāsas indekss sarakstā `COLORS` vai `-1`, ja nav nevienas. |
| `ColorDisplay` | `sample` | `Style()` | Stils, kurā zīmē paraugu. |
| `ColorDisplay` | `text` | `" Text "` | Kas tiek rādīts, atkārtots pa visu skatu (tulkots). |

Krāsas zīmē pēc nosaukuma, tāpēc `blue` ir tas, ko terminālis vai piesprausta palete zīmē kā zilu. `ColorDisplay`
nekad nepaņem tastatūru.

## Taustiņi

| Taustiņš | Ko tas dara |
|---|---|
| Left, Right | Iepriekšējā vai nākamā krāsa, pārejot pa apli |
| Up, Down | Rinda augšup vai lejup; pāri malai uz nākamo kolonnu, tāpēc turēts taustiņš apstaigā visas krāsas |

Klikšķis izvēlas šūnu zem rādītāja; virzot peli virs šūnas, tiek parādīts krāsas nosaukums.

## Skatīt arī

- [`ColorSelector` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [Stila lapas](../06-stylesheets.md)
