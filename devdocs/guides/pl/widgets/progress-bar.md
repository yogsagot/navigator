<!-- source: 78e589ee2582 -->
# ProgressBar

Pasek, który wypełnia się w miarę postępu pracy: `value` z `total`, rysowany znakami wskaźnika DOS Navigatora, `█`
dla części wykonanej i `▒` dla reszty. Jest tak długi, jak mówi to, co go umieszcza; procent albo licznik obok niego
pisze się samemu.

![Okno dialogowe kopiowania plików, pasek wypełniony w dwóch piątych i 40% pod nim](../../en/widgets/shots/progress-bar.svg)

## W znacznikach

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

`value` i `total` wiąże się z tym, co liczy pracę; pasek przerysowuje się, gdy zmieni się którakolwiek z nich.

## W Pythonie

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

Praca wykonywana w wątku zgłasza postęp do zwykłych pól; do `value` kopiuje się je na pętli (zegarem albo wysłanym
zdarzeniem), nigdy z samego wątku.

## Właściwości

| Właściwość | Domyślnie | Co to jest |
|---|---|---|
| `value` | `0` | Jak daleko doszła praca. |
| `total` | `0` | Jak daleko sięga. `0` lub mniej to praca bez zawartości, pokazywana jako ukończona. |
| `fraction` | obliczana | Ile jest zrobione, od 0 do 1. |
| `percent` | obliczana | Cały procent, zaokrąglony w dół: 100 dopiero po ukończeniu. |

| Właściwość stylu | Domyślnie | Co to jest |
|---|---|---|
| `chars` | `dos` | Znaki: `dos` (`█▒`) lub `ascii` (`#.`). |
| część `::done` | styl widżetu | Część wykonana, aby arkusz mógł ją pokolorować inaczej niż resztę. |

Jego wysokość to domyślnie jeden wiersz. Gdy nie ma własnego `tooltip`, zatrzymanie na nim myszy pokazuje dokładnie,
ile jest zrobione, z ilu i ile zostało.

## Zobacz też

- [`ProgressBar` w dokumentacji biblioteki](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- [Spinner](spinner.md) dla pracy, której końca nie da się określić
- [Pętla zdarzeń](../02-event-loop.md) o zgłaszaniu postępu z wątku
