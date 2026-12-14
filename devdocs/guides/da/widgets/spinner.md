<!-- source: b45439e2b546 -->
# Spinner

Én celle, der drejer, mens arbejdet står på: til arbejde, hvis afslutning ikke kan forudsiges, så en boks, der siger
*Læser fil*, ikke ligner et program, der hænger. Den går selv videre hvert `interval` millisekund, så længe den er på
skærmen.

![En boks, der læser en fil, med en spinner, der drejer ved siden af dens meddelelse](../../en/widgets/shots/spinner.svg)

## I markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.spinner import Spinner

#: Work of unknown length.
ReadingBox(Dialog):
    modal_width: 34
    modal_height: 5
    title: ""
    buttons: "none"

    Spinner:
        id: spinner
        x: 9
        y: 2
        width: 1
        height: 1

    StaticText:
        x: 11
        y: 2
        width: 20
        text: "Reading file"
```

## I Python

<!-- shot: 40x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.spinner import Spinner


def example() -> Dialog:
    dialog = Dialog(title="", buttons="none", modal_width=34, modal_height=5)
    Spinner(parent=dialog, x=9, y=2, width=1, height=1)
    StaticText(parent=dialog, x=11, y=2, width=20, text="Reading file")
    return dialog
```

Den begynder at dreje, når den monteres, og stopper, når den fjernes: intet at starte eller stoppe i hånden. Sæt
`interval` til `0` for at få den til at stå stille, eller skjul den (`visible`), når arbejdet er gjort.

## Egenskaber

| Egenskab | Standard | Hvad den er |
|---|---|---|
| `interval` | `100` | Millisekunder mellem billeder; `0` eller mindre får den til at stå stille. |
| `frame` | `0` | Hvilket billede der vises; det tæller op for evigt, cellen viser det modulo sættets længde. |

| Stilegenskab | Standard | Hvad den er |
|---|---|---|
| `frames` | `auto` | De tegn, den drejer igennem: `auto` og `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) eller `ascii`. |

Dens egne værdier tildeles efter konstruktionen (`spinner.interval = 0`), de gives ikke som nøgleordsargumenter.

## Se også

- [`Spinner` i biblioteksreferencen](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md) til arbejde, hvis længde er kendt
- [Timer](timer.md), som kører på det samme ur
