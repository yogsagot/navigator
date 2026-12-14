<!-- source: 54ae5f94b021 -->
# ColorSelector

Keturių iš keturių langelių tinklelis su šešiolika PC spalvų, iš kurių viena pasirinkta: Turbo Vision
`TColorSelector`. Jo partneris `ColorDisplay` rodo teksto pavyzdį renkamomis spalvomis. Iš jų sudarytas Navigator
langas *Parinktys > Spalvos*.

![Teksto ir fono spalvų parinkikliai su teksto pavyzdžiu pasirinkta pora](../../en/widgets/shots/color-selector.svg)

## Žymėjime

`color` yra indeksas į `COLORS`, šešiolika pavadinimų atributų baito tvarka. `ColorDisplay`, susietas su dviem
parinkikliais, seka juos, kai jie keičiasi:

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

## Python kalba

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

Parinkiklis yra dvylikos stulpelių (keturi langeliai po tris) ir keturių eilučių. `choose(index)` yra tai, ką daro
klavišas arba spustelėjimas; `color` yra `-1`, kai kviečiančiojo turima spalva nėra nė viena iš šešiolikos, ir tada
nepažymėtas joks langelis.

## Savybės

| Valdiklis | Savybė | Numatytoji reikšmė | Kas tai yra |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | Pasirinktos spalvos indeksas `COLORS`, arba `-1`, jei nėra jokios. |
| `ColorDisplay` | `sample` | `Style()` | Stilius, kuriuo piešiamas pavyzdys. |
| `ColorDisplay` | `text` | `" Text "` | Kas rodoma, kartojant per visą vaizdą (išverstas). |

Spalvos piešiamos pagal pavadinimą, todėl `blue` yra tai, ką mėlynai spalvai piešia terminalas arba prisegta
paletė. `ColorDisplay` niekada neperima klaviatūros.

## Klavišai

| Klavišas | Ką jis daro |
|---|---|
| Left, Right | Ankstesnė arba kita spalva, apsukant ratu |
| Up, Down | Eilute aukštyn arba žemyn; peržengus kraštą – į kitą stulpelį, todėl laikomas klavišas pereina visas spalvas |

Spustelėjimas pasirenka langelį po žymikliu; užvedus ant jo rodomas spalvos pavadinimas.

## Taip pat žr.

- [`ColorSelector` bibliotekos žinyne](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [Stilių lapai](../06-stylesheets.md)
