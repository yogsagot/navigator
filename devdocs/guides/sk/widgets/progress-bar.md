<!-- source: 78e589ee2582 -->
# ProgressBar

Pruh, ktorý sa plní, ako postupuje práca: `value` z `total`, kreslený znakmi ukazovateľa DOS Navigatora, `█` pre
hotovú časť a `▒` pre zvyšok. Je taký dlhý, ako určí ten, kto ho umiestňuje; percentá alebo počet vedľa neho
napíšete sami.

![Dialógové okno kopírujúce súbory, jeho pruh naplnený na dve pätiny a pod ním 40%](../../en/widgets/shots/progress-bar.svg)

## V značkovaní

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

Naviažte `value` a `total` na to, čo prácu počíta; pruh sa prekreslí pri každej zmene niektorej z nich.

## V Pythone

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

Práca vo vlákne hlási do obyčajných polí; do `value` ich kopírujte na slučke (časovačom alebo odoslanou udalosťou),
nikdy nie zo samotného vlákna.

## Vlastnosti

| Vlastnosť | Predvolená hodnota | Čo to je |
|---|---|---|
| `value` | `0` | Kam práca pokročila. |
| `total` | `0` | Kam až siaha. `0` alebo menej je práca bez obsahu, zobrazená ako hotová. |
| `fraction` | vypočítaná | Koľko je hotové, od 0 do 1. |
| `percent` | vypočítaná | Celé percentá zaokrúhlené nadol: 100 len po dokončení. |

| Vlastnosť štýlu | Predvolená hodnota | Čo to je |
|---|---|---|
| `chars` | `dos` | Znaky: `dos` (`█▒`) alebo `ascii` (`#.`). |
| časť `::done` | štýl widgetu | Hotová časť, aby ju šablóna mohla zafarbiť inak než zvyšok. |

Jeho výška je predvolene jeden riadok. Bez vlastnej `tooltip` ukáže myš, ktorá nad ním zostane, presne koľko je
hotové, z koľkých a koľko zostáva.

## Pozri tiež

- [`ProgressBar` v referenčnej príručke knižnice](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- [Spinner](spinner.md) pre prácu, ktorej koniec sa nedá určiť
- [Slučka udalostí](../02-event-loop.md) pre hlásenie z vlákna
