<!-- source: b45439e2b546 -->
# Spinner

Én celle som snurrer mens arbeid pågår: for arbeid der slutten ikke kan forutsies, slik at en boks som sier *Reading file*, ikke ser ut som et program som har hengt seg. Den går videre av seg selv, hvert `interval` millisekund, mens den er på skjermen.

![En boks som leser en fil, med en spinner som snurrer ved siden av meldingen](../../en/widgets/shots/spinner.svg)

## I markering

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

Den begynner å snurre når den monteres, og stopper når den fjernes: det er ingenting å starte eller stoppe for hånd. Sett `interval` til `0` for å la den stå stille, eller skjul den (`visible`) når arbeidet er gjort.

## Egenskaper

| Egenskap | Standard | Hva den er |
|---|---|---|
| `interval` | `100` | Millisekunder mellom bildene; `0` eller mindre lar den stå stille. |
| `frame` | `0` | Hvilket bilde som vises; det teller oppover for alltid, og cellen viser det modulo settets lengde. |

| Stilegenskap | Standard | Hva den er |
|---|---|---|
| `frames` | `auto` | Tegnene den snurrer gjennom: `auto` og `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) eller `ascii`. |

Dens egne verdier tilordnes etter konstruksjonen (`spinner.interval = 0`), de sendes ikke som nøkkelordargumenter.

## Se også

- [`Spinner` i bibliotekreferansen](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md) for arbeid der lengden er kjent
- [Timer](timer.md), som går på den samme klokken
