<!-- source: b45439e2b546 -->
# Spinner

Eén cel die draait terwijl er werk gebeurt: voor werk waarvan het einde niet te voorspellen is, zodat een vak met
*Bestand lezen* er niet uitziet als een vastgelopen programma. Het gaat vanzelf verder, elke `interval` milliseconden,
zolang het op het scherm staat.

![Een vak dat een bestand leest, met een spinner die naast zijn melding draait](../../en/widgets/shots/spinner.svg)

## In opmaak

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

## In Python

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

Het begint te draaien wanneer het gekoppeld wordt en stopt wanneer het verwijderd wordt: niets om met de hand te
starten of te stoppen. Zet `interval` op `0` om het stil te zetten, of verberg het (`visible`) zodra het werk klaar is.

## Eigenschappen

| Eigenschap | Standaard | Wat het is |
|---|---|---|
| `interval` | `100` | Milliseconden tussen frames; `0` of minder zet het stil. |
| `frame` | `0` | Welk frame getoond wordt; het telt eindeloos op, de cel toont het modulo de lengte van de set. |

| Stijleigenschap | Standaard | Wat het is |
|---|---|---|
| `frames` | `auto` | De tekens die het doorloopt: `auto` en `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) of `ascii`. |

Zijn eigen waarden worden na de constructie toegewezen (`spinner.interval = 0`), niet als keywords meegegeven.

## Zie ook

- [`Spinner` in de bibliotheekreferentie](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md) voor werk waarvan de lengte bekend is
- [Timer](timer.md), dat op dezelfde klok loopt
