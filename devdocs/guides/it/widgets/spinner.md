<!-- source: b45439e2b546 -->
# Spinner

Una cella che gira mentre il lavoro procede: per un lavoro di cui non si può prevedere la fine, così che un riquadro
che dice *Reading file* non sembri un programma bloccato. Avanza da solo, ogni `interval` millisecondi, finché è
sullo schermo.

![Un riquadro che legge un file, con uno spinner che gira accanto al messaggio](../../en/widgets/shots/spinner.svg)

## Nel markup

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

Comincia a girare quando viene montato e si ferma quando viene rimosso: nulla da avviare o fermare a mano. Imposta
`interval` a `0` per tenerlo fermo, oppure nascondilo (`visible`) quando il lavoro è finito.

## Proprietà

| Proprietà | Predefinito | Che cos'è |
|---|---|---|
| `interval` | `100` | Millisecondi tra un frame e l'altro; `0` o meno lo tiene fermo. |
| `frame` | `0` | Quale frame è mostrato; conta in avanti all'infinito, la cella lo mostra modulo la lunghezza della serie. |

| Proprietà di stile | Predefinito | Che cos'è |
|---|---|---|
| `frames` | `auto` | I caratteri che fa girare: `auto` e `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) o `ascii`. |

I suoi valori si assegnano dopo la costruzione (`spinner.interval = 0`), non si passano come argomenti keyword.

## Vedi anche

- [`Spinner` nel riferimento della libreria](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md) per un lavoro di cui si conosce la durata
- [Timer](timer.md), che funziona con lo stesso orologio
