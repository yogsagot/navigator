<!-- source: 78e589ee2582 -->
# ProgressBar

Ein Balken, der sich füllt, während die Arbeit vorankommt: `value` von `total`, gezeichnet mit den Anzeigezeichen
von DOS Navigator, `█` für den erledigten Teil und `▒` für den Rest. Er ist so lang, wie es derjenige festlegt, der
ihn platziert; die Prozentzahl oder einen Zähler daneben schreiben Sie selbst.

![Ein Dialog beim Kopieren von Dateien, sein Balken zu zwei Fünfteln gefüllt und darunter 40%](../../en/widgets/shots/progress-bar.svg)

## In Markup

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

Binden Sie `value` und `total` an das, was die Arbeit zählt; der Balken wird neu gezeichnet, sobald sich einer der
beiden Werte ändert.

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

Arbeit auf einem Thread meldet ihren Fortschritt in einfache Felder; kopieren Sie diese auf der Schleife nach
`value` (mit einem Timer oder einem gesendeten Ereignis), nie vom Thread selbst aus.

## Eigenschaften

| Eigenschaft | Standard | Bedeutung |
|---|---|---|
| `value` | `0` | Wie weit die Arbeit gekommen ist. |
| `total` | `0` | Wie weit sie reicht. `0` oder weniger ist Arbeit ohne Inhalt und wird als erledigt gezeigt. |
| `fraction` | berechnet | Wie viel erledigt ist, von 0 bis 1. |
| `percent` | berechnet | Ganze Prozent, abgerundet: 100 erst, wenn fertig. |

| Stileigenschaft | Standard | Bedeutung |
|---|---|---|
| `chars` | `dos` | Die Zeichen: `dos` (`█▒`) oder `ascii` (`#.`). |
| Teil `::done` | der Style des Widgets | Der erledigte Teil, damit ein Stylesheet ihn anders als den Rest einfärben kann. |

Seine Höhe ist standardmäßig eine Zeile. Ohne eigenen `tooltip` zeigt die Maus, die auf ihm ruht, genau, wie viel
erledigt ist, von wie viel, und was übrig bleibt.

## Siehe auch

- [`ProgressBar` in der Bibliotheksreferenz](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- [Spinner](spinner.md) für Arbeit, deren Ende sich nicht absehen lässt
- [Die Ereignisschleife](../02-event-loop.md) zum Melden aus einem Thread
