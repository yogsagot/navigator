<!-- source: 78e589ee2582 -->
# ProgressBar

Una barra que s'omple a mesura que es fa la feina: `value` sobre `total`, dibuixada amb els caràcters d'indicador de
DOS Navigator, `█` per a la part feta i `▒` per a la resta. Fa la llargada que diu qui la col·loca; el percentatge o el
recompte del costat l'heu d'escriure vosaltres.

![Un quadre de diàleg que copia fitxers, amb la barra plena en dues cinquenes parts i 40% a sota](../../en/widgets/shots/progress-bar.svg)

## En marcatge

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

Vinculeu `value` i `total` al que compti la feina; la barra es repinta cada vegada que canvia l'un o l'altre.

## En Python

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

La feina feta en un fil informa en camps simples; copieu-los a `value` des del bucle (un temporitzador o un
esdeveniment enviat), mai des del fil mateix.

## Propietats

| Propietat | Per defecte | Què és |
|---|---|---|
| `value` | `0` | Fins on ha arribat la feina. |
| `total` | `0` | Fins on arriba. `0` o menys és una feina buida, que es mostra com a feta. |
| `fraction` | calculat | Quanta part està feta, de 0 a 1. |
| `percent` | calculat | El percentatge enter, arrodonit cap avall: 100 només quan s'ha acabat. |

| Propietat d'estil | Per defecte | Què és |
|---|---|---|
| `chars` | `dos` | Els caràcters: `dos` (`█▒`) o `ascii` (`#.`). |
| part `::done` | l'estil del giny | La part feta, perquè un full d'estils l'acoloreixi a part de la resta. |

La seva alçada per defecte és d'una fila. Sense cap `tooltip` propi, deixar-hi reposar el ratolí mostra exactament
quant s'ha fet, de quant, i què queda.

## Vegeu també

- [`ProgressBar` a la referència de la biblioteca](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- [Spinner](spinner.md) per a una feina el final de la qual no es pot saber
- [El bucle d'esdeveniments](../02-event-loop.md) per informar des d'un fil
