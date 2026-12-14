<!-- source: 78e589ee2582 -->
# ProgressBar

Vrstica, ki se polni, ko delo napreduje: `value` od `total`, narisana z znaki merilnika DOS Navigatorja, `█` za
opravljeni del in `▒` za preostanek. Dolga je toliko, kolikor reče tisti, ki jo postavi; odstotek ali števec ob njej
napišete sami.

![Pogovorno okno, ki kopira datoteke, z vrstico, napolnjeno do dveh petin, in 40% pod njo](../../en/widgets/shots/progress-bar.svg)

## V oznakah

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

Vežite `value` in `total` na tisto, kar šteje delo; vrstica se ponovno izriše, kadar se spremeni katera koli od njiju.

## V Pythonu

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

Delo v niti poroča v navadna polja; v `value` jih prepišite na zanki (s časovnikom ali z objavljenim dogodkom),
nikoli iz same niti.

## Lastnosti

| Lastnost | Privzeto | Kaj je |
|---|---|---|
| `value` | `0` | Kako daleč je delo. |
| `total` | `0` | Kako daleč seže. `0` ali manj je delo brez vsebine, prikazano kot opravljeno. |
| `fraction` | izračunana | Koliko je opravljenega, od 0 do 1. |
| `percent` | izračunana | Celi odstotki, zaokroženi navzdol: 100 šele, ko je končano. |

| Slogovna lastnost | Privzeto | Kaj je |
|---|---|---|
| `chars` | `dos` | Znaki: `dos` (`█▒`) ali `ascii` (`#.`). |
| del `::done` | slog gradnika | Opravljeni del, da ga slogovna datoteka pobarva drugače od preostanka. |

Njena višina je privzeto ena vrstica. Če nima lastnega namiga (`tooltip`), miška, ki počiva na njej, pokaže
natanko, koliko je opravljenega, od koliko in koliko ostane.

## Glejte tudi

- [`ProgressBar` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- [Spinner](spinner.md) za delo, katerega konca ni mogoče predvideti
- [Zanka dogodkov](../02-event-loop.md) za poročanje iz niti
