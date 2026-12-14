<!-- source: 78e589ee2582 -->
# ProgressBar

O bară care se umple pe măsură ce lucrul avansează: `value` din `total`, desenată cu caracterele de indicator ale DOS
Navigator, `█` pentru partea făcută și `▒` pentru rest. Are lungimea pe care o spune cel care o așază; procentul sau un
contor de lângă ea le scrieți dumneavoastră.

![O casetă de dialog care copiază fișiere, cu bara plină în proporție de două cincimi și 40% sub ea](../../en/widgets/shots/progress-bar.svg)

## În marcaj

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

Legați `value` și `total` de ceea ce numără lucrul; bara se redesenează ori de câte ori se schimbă oricare dintre ele.

## În Python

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

Lucrul făcut pe un fir de execuție (thread) raportează în câmpuri simple; copiați-le în `value` pe buclă (un
temporizator sau un eveniment trimis), niciodată direct din fir.

## Proprietăți

| Proprietate | Implicit | Ce este |
|---|---|---|
| `value` | `0` | Cât de departe a ajuns lucrul. |
| `total` | `0` | Până unde merge. `0` sau mai puțin este un lucru fără nimic în el, afișat ca terminat. |
| `fraction` | calculată | Cât s-a făcut, de la 0 la 1. |
| `percent` | calculată | Procentul întreg, rotunjit în jos: 100 doar la terminare. |

| Proprietate de stil | Implicit | Ce este |
|---|---|---|
| `chars` | `dos` | Caracterele: `dos` (`█▒`) sau `ascii` (`#.`). |
| partea `::done` | stilul widgetului | Partea făcută, pentru ca o foaie de stil să o coloreze separat de rest. |

Înălțimea ei implicită este un rând. Fără un `tooltip` propriu, ținând mouse-ul deasupra ei se arată exact cât s-a
făcut, din cât și ce a rămas.

## Vedeți și

- [`ProgressBar` în referința bibliotecii](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- [Spinner](spinner.md) pentru un lucru al cărui sfârșit nu se poate ști
- [Bucla de evenimente](../02-event-loop.md) pentru raportarea dintr-un fir
