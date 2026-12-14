<!-- source: 78e589ee2582 -->
# ProgressBar

Traka koja se puni kako posao napreduje: `value` od `total`, nacrtana znakovima mjerača DOS Navigatora, `█` za
obavljeni dio i `▒` za ostatak. Dugačka je koliko kaže onaj tko je postavlja; postotak ili brojač pokraj nje pišete
sami.

![Dijaloški okvir koji kopira datoteke, traka do dvije petine puna i 40% ispod nje](../../en/widgets/shots/progress-bar.svg)

## U označavanju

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

Vežite `value` i `total` na ono što broji posao; traka se ponovno iscrtava kad god se bilo koje od njih promijeni.

## U Pythonu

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

Posao koji se obavlja na niti javlja napredak u obična polja; kopirajte ih u `value` na petlji (tajmerom ili
poslanim događajem), nikad iz same niti.

## Svojstva

| Svojstvo | Zadano | Što je |
|---|---|---|
| `value` | `0` | Dokle je posao stigao. |
| `total` | `0` | Dokle ide. `0` ili manje je posao u kojem nema ničega, prikazan kao gotov. |
| `fraction` | izračunato | Koliko je obavljeno, od 0 do 1. |
| `percent` | izračunato | Cijeli postotak, zaokružen nadolje: 100 tek kad je gotovo. |

| Svojstvo stila | Zadano | Što je |
|---|---|---|
| `chars` | `dos` | Znakovi: `dos` (`█▒`) ili `ascii` (`#.`). |
| Dio `::done` | stil widgeta | Obavljeni dio, da ga stilska tablica oboji drukčije od ostatka. |

Visina mu je zadano jedan redak. Bez vlastitog `tooltip`, kad miš miruje na njemu, prikazuje točno koliko je
obavljeno, od koliko i što je preostalo.

## Vidi također

- [`ProgressBar` u referentnom priručniku knjižnice](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- [Spinner](spinner.md) za posao čiji se kraj ne može predvidjeti
- [Petlja događaja](../02-event-loop.md) za javljanje iz niti
