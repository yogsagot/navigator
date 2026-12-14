<!-- source: b45439e2b546 -->
# Spinner

Jedna ćelija koja se okreće dok rad traje: za rad čiji se kraj ne može predvidjeti, kako okvir s porukom
*Reading file* ne bi izgledao kao program koji je zapeo. Sam se pomiče dalje, svakih `interval` milisekundi, dok je
na zaslonu.

![Okvir koji čita datoteku, s pokazateljem vrtnje koji se okreće pokraj poruke](../../en/widgets/shots/spinner.svg)

## U označavanju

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

## U Pythonu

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

Počinje se okretati kad je montiran, a prestaje kad je uklonjen: ništa ne treba ručno pokretati ni zaustavljati.
Postavite `interval` na `0` da biste ga zaustavili ili ga sakrijte (`visible`) kad je rad gotov.

## Svojstva

| Svojstvo | Zadano | Što je |
|---|---|---|
| `interval` | `100` | Milisekunde između sličica; `0` ili manje ga zaustavlja. |
| `frame` | `0` | Koja se sličica prikazuje; broji unedogled, a ćelija je prikazuje modulo duljine skupa. |

| Svojstvo stila | Zadano | Što je |
|---|---|---|
| `frames` | `auto` | Znakovi kroz koje se okreće: `auto` i `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) ili `ascii`. |

Njegove vlastite vrijednosti dodjeljuju se nakon konstrukcije (`spinner.interval = 0`), ne prosljeđuju se kao ključni
argumenti.

## Vidi također

- [`Spinner` u referentnom priručniku knjižnice](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md) za rad čija je duljina poznata
- [Timer](timer.md), koji radi na istom satu
