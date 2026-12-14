<!-- source: b45439e2b546 -->
# Spinner

Una cel·la que gira mentre la feina avança: per a una feina el final de la qual no es pot saber, perquè un quadre que
diu *S'està llegint el fitxer* no sembli un programa penjat. Avança per si sol, cada `interval` mil·lisegons, mentre
és a la pantalla.

![Un quadre llegint un fitxer, amb un indicador giratori al costat del seu missatge](../../en/widgets/shots/spinner.svg)

## En marcatge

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

## En Python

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

Comença a girar quan es munta i s'atura quan s'elimina: no cal engegar-lo ni aturar-lo a mà. Poseu `interval` a `0`
per deixar-lo quiet, o amagueu-lo (`visible`) un cop acabada la feina.

## Propietats

| Propietat | Per defecte | Què és |
|---|---|---|
| `interval` | `100` | Mil·lisegons entre fotogrames; `0` o menys el deixa quiet. |
| `frame` | `0` | Quin fotograma es mostra; compta cap amunt indefinidament, i la cel·la el mostra mòdul la llargada del joc. |

| Propietat d'estil | Per defecte | Què és |
|---|---|---|
| `frames` | `auto` | Els caràcters pels quals gira: `auto` i `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) o `ascii`. |

Els seus propis valors s'assignen després de la construcció (`spinner.interval = 0`), no es passen com a arguments de
paraula clau.

## Vegeu també

- [`Spinner` a la referència de la biblioteca](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md) per a una feina la llargada de la qual se sap
- [Timer](timer.md), que funciona amb el mateix rellotge
