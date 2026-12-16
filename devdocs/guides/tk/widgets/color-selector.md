<!-- source: 54ae5f94b021 -->
# ColorSelector

PC-niň on alty reňkiniň dörde dört gözenegi, olaryň biri saýlanan: Turbo Vision-yň `TColorSelector`-y. Onuň jübüti
`ColorDisplay` saýlanýan reňklerde tekst nusgasyny görkezýär. Navigator-daky *Parametrler > Reňkler* olardan
gurlandyr.

![Ön reňk we fon reňk saýlaýjylary, saýlanan jübütde tekst nusgasy bilen](../../en/widgets/shots/color-selector.svg)

## Belgilemede

`color` atribut baýtynyň tertibindäki on alty at bolan `COLORS`-daky indeksdir. Iki saýlaýja baglanan
`ColorDisplay` olar üýtgedikçe olara eýerýär:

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

## Python-da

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

Saýlaýjy on iki sütün (üç sütünli dört öýjük) we dört hatar. `choose(index)` düwmäniň ýa-da basyşyň edýän işidir;
çagyryjynyň saklaýan reňki on altysynyň hiç biri bolmasa, `color` `-1` bolýar, şonda hiç bir öýjük bellenmeýär.

## Häsiýetler

| Widjet | Häsiýet | Adaty baha | Näme |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | Saýlanan reňkiň `COLORS`-daky indeksi ýa-da hiç biri üçin `-1`. |
| `ColorDisplay` | `sample` | `Style()` | Nusganyň çyzylýan stili. |
| `ColorDisplay` | `text` | `" Text "` | Görkezilýän zat, görnüşiň boýunça gaýtalanýar (terjime edilýär). |

Reňkler at boýunça çyzylýar, şonuň üçin `blue` terminalyň ýa-da berkidilen palitranyň gök üçin näme çyzýan bolsa,
şoldur. `ColorDisplay` hiç haçan klawiaturany almaýar.

## Düwmeler

| Düwme | Näme edýär |
|---|---|
| Left, Right | Öňki ýa-da indiki reňk, ahyryndan başyna aýlanýar |
| Up, Down | Bir hatar ýokary ýa-da aşak; gyrasyndan indiki sütüne geçýär, şonuň üçin basylyp saklanýan düwme ähli reňkleriň üstünden geçýär |

Basyş syçan görkezijisiniň astyndaky öýjügi saýlaýar; syçany onuň üstünde saklamak reňkiň adyny görkezýär.

## Şeýle hem serediň

- [`ColorSelector` kitaphana salgylanmasynda](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [Stil tablisalary](../06-stylesheets.md)
