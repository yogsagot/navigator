<!-- source: 78e589ee2582 -->
# ProgressBar

Josla, kas pildās, darbam virzoties: `value` no `total`, zīmēta ar DOS Navigator mērjoslas rakstzīmēm, `█` paveiktajai daļai un `▒` pārējai. Tā ir tik gara, cik nosaka tas, kas to novieto; procentus vai skaitu blakus tai rakstāt jūs paši.

![Dialogs, kas kopē failus: tā josla divas piektdaļas pilna, zem tās 40%](../../en/widgets/shots/progress-bar.svg)

## Iezīmēšanā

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

Piesaistiet `value` un `total` tam, kas skaita darbu; josla pārzīmējas, kad mainās kāda no tām.

## Python kodā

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

Pavedienā veikts darbs ziņo vienkāršos laukos; kopējiet tos uz `value` ciklā (ar taimeri vai nosūtītu notikumu), nekad no paša pavediena.

## Īpašības

| Īpašība | Noklusējums | Kas tā ir |
|---|---|---|
| `value` | `0` | Cik tālu darbs ir ticis. |
| `total` | `0` | Cik tālu tas iet. `0` vai mazāk ir darbs, kurā nekā nav; tiek rādīts kā pabeigts. |
| `fraction` | aprēķināta | Cik daudz ir paveikts, no 0 līdz 1. |
| `percent` | aprēķināta | Veseli procenti, noapaļoti uz leju: 100 tikai tad, kad pabeigts. |

| Stila īpašība | Noklusējums | Kas tā ir |
|---|---|---|
| `chars` | `dos` | Rakstzīmes: `dos` (`█▒`) vai `ascii` (`#.`). |
| `::done` daļa | logrīka stils | Paveiktā daļa, lai stila lapa to varētu iekrāsot atšķirīgi no pārējās. |

Tās augstums pēc noklusējuma ir viena rinda. Ja tai nav sava `tooltip`, peles pakavēšanās virs tās rāda, cik tieši ir paveikts, no cik un kas vēl atlicis.

## Skatīt arī

- [`ProgressBar` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- [Spinner](spinner.md) darbam, kura beigas nevar paredzēt
- [Notikumu cikls](../02-event-loop.md) par ziņošanu no pavediena
