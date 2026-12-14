<!-- source: 78e589ee2582 -->
# ProgressBar

Een balk die zich vult naarmate het werk vordert: `value` van `total`, getekend met de metertekens van DOS Navigator, `█` voor het voltooide deel en `▒` voor de rest. Hij is zo lang als degene die hem plaatst zegt; het percentage of een telling ernaast schrijft u zelf.

![Een dialoogvenster dat bestanden kopieert, de balk voor twee vijfde gevuld en 40% eronder](../../en/widgets/shots/progress-bar.svg)

## In opmaak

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

Bind `value` en `total` aan wat het werk telt; de balk wordt opnieuw getekend zodra een van beide verandert.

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

Werk dat op een thread wordt gedaan rapporteert in gewone velden; kopieer die in de loop naar `value` (met een timer, of een geposte event), nooit vanuit de thread zelf.

## Eigenschappen

| Eigenschap | Standaard | Wat het is |
|---|---|---|
| `value` | `0` | Hoe ver het werk is gekomen. |
| `total` | `0` | Hoe ver het gaat. `0` of minder is werk zonder inhoud, getoond als voltooid. |
| `fraction` | berekend | Hoeveel er gedaan is, van 0 tot 1. |
| `percent` | berekend | Hele procenten, naar beneden afgerond: alleen 100 als het klaar is. |

| Stijleigenschap | Standaard | Wat het is |
|---|---|---|
| `chars` | `dos` | De tekens: `dos` (`█▒`) of `ascii` (`#.`). |
| Deel `::done` | de stijl van de widget | Het voltooide deel, zodat een stylesheet het anders dan de rest kan kleuren. |

De hoogte is standaard één rij. Zonder eigen `tooltip` toont de muis die erop rust precies hoeveel er gedaan is, van hoeveel, en wat er nog over is.

## Zie ook

- [`ProgressBar` in de bibliotheekreferentie](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- [Spinner](spinner.md) voor werk waarvan het einde niet te voorspellen is
- [De eventloop](../02-event-loop.md) voor rapporteren vanuit een thread
