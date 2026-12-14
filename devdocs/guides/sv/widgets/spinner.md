<!-- source: b45439e2b546 -->
# Spinner

En cell som snurrar medan arbetet pågår: för arbete vars slut inte går att förutsäga, så att en ruta som säger
*Läser fil* inte ser ut som ett program som har hängt sig. Den går vidare av sig själv, var `interval`:e
millisekund, medan den finns på skärmen.

![En ruta som läser en fil, med en snurra bredvid sitt meddelande](../../en/widgets/shots/spinner.svg)

## I märkspråket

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

Den börjar snurra när den monteras och slutar när den tas bort: inget att starta eller stoppa för hand. Sätt
`interval` till `0` för att låta den stå still, eller dölj den (`visible`) när arbetet är klart.

## Egenskaper

| Egenskap | Standard | Vad det är |
|---|---|---|
| `interval` | `100` | Millisekunder mellan bildrutorna; `0` eller mindre låter den stå still. |
| `frame` | `0` | Vilken bildruta som visas; den räknas upp för alltid, och cellen visar den modulo uppsättningens längd. |

| Stilegenskap | Standard | Vad det är |
|---|---|---|
| `frames` | `auto` | Tecknen den snurrar genom: `auto` och `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) eller `ascii`. |

Dess egna värden tilldelas efter konstruktionen (`spinner.interval = 0`) och skickas inte som nyckelordsargument.

## Se även

- [`Spinner` i biblioteksreferensen](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md) för arbete vars längd är känd
- [Timer](timer.md), som går på samma klocka
