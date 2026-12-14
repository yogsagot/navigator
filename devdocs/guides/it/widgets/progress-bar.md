<!-- source: 78e589ee2582 -->
# ProgressBar

Una barra che si riempie man mano che il lavoro procede: `value` su `total`, disegnata con i caratteri dell'indicatore
di DOS Navigator, `█` per la parte svolta e `▒` per il resto. È lunga quanto dice chi la colloca; la percentuale o un
conteggio accanto li scrivi tu.

![Una finestra di dialogo che copia file, la sua barra piena per due quinti e 40% sotto](../../en/widgets/shots/progress-bar.svg)

## Nel markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.progress_bar import ProgressBar

#: How far a copy has got.
CopyProgress(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Copying"
    buttons: "none"

    #: Bytes copied so far, and how many there are.
    property done: 0
    property size: 0

    StaticText:
        y: 2
        anchors:
            left: 2
            right: 2
        text: "readme.txt"

    ProgressBar:
        id: bar
        y: 4
        anchors:
            left: 2
            right: 2
        value: root.done
        total: root.size

    StaticText:
        y: 5
        anchors:
            left: 2
            right: 2
        align: "center"
        text: "%d%%" % bar.percent
```

Collega `value` e `total` a ciò che conta il lavoro; la barra si ridisegna ogni volta che uno dei due cambia.

## In Python

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.progress_bar import ProgressBar


def example() -> Dialog:
    dialog = Dialog(title="Copying", buttons="none", modal_width=40, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=36, text="readme.txt")
    bar = ProgressBar(parent=dialog, x=2, y=4, width=36)
    bar.total = 2_000_000                     # its own values are assigned, not passed
    bar.value = 800_000                       # from the worker's progress, as it goes
    StaticText(parent=dialog, x=2, y=5, width=36, align="center", text=f"{bar.percent}%")
    return dialog
```

Il lavoro svolto in un thread riporta i progressi in campi semplici; copiali in `value` nel ciclo degli eventi (con un
timer o con un evento inviato), mai dal thread stesso.

## Proprietà

| Proprietà | Predefinito | Che cos'è |
|---|---|---|
| `value` | `0` | Fin dove è arrivato il lavoro. |
| `total` | `0` | Fin dove arriva. `0` o meno è un lavoro senza nulla dentro, mostrato come finito. |
| `fraction` | calcolato | Quanto è svolto, da 0 a 1. |
| `percent` | calcolato | La percentuale intera, arrotondata per difetto: 100 solo a lavoro finito. |

| Proprietà di stile | Predefinito | Che cos'è |
|---|---|---|
| `chars` | `dos` | I caratteri: `dos` (`█▒`) o `ascii` (`#.`). |
| parte `::done` | lo stile del widget | La parte svolta, perché un foglio di stile la colori diversamente dal resto. |

La sua altezza predefinita è di una riga. Senza un `tooltip` proprio, tenendoci sopra il mouse mostra esattamente
quanto è svolto, su quanto, e quanto resta.

## Vedi anche

- [`ProgressBar` nel riferimento della libreria](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- [Spinner](spinner.md) per un lavoro di cui non si può sapere la fine
- [Il ciclo degli eventi](../02-event-loop.md) per riportare i progressi da un thread
