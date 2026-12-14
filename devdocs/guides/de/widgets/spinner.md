<!-- source: b45439e2b546 -->
# Spinner

Eine Zelle, die sich dreht, während gearbeitet wird: für Arbeit, deren Ende sich nicht absehen lässt, damit ein Feld mit der Meldung *Datei wird gelesen* nicht wie ein hängendes Programm aussieht. Es dreht sich von selbst weiter, alle `interval` Millisekunden, solange es auf dem Bildschirm ist.

![Ein Feld, das eine Datei liest, mit einem sich drehenden Spinner neben seiner Meldung](../../en/widgets/shots/spinner.svg)

## In Markup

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

## In Python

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

Es beginnt sich zu drehen, wenn es eingehängt wird, und hört auf, wenn es entfernt wird: Von Hand ist nichts zu starten oder anzuhalten. Setzen Sie `interval` auf `0`, um es anzuhalten, oder verbergen Sie es (`visible`), sobald die Arbeit erledigt ist.

## Eigenschaften

| Eigenschaft | Standard | Bedeutung |
|---|---|---|
| `interval` | `100` | Millisekunden zwischen den Frames; `0` oder weniger hält es an. |
| `frame` | `0` | Welcher Frame angezeigt wird; er zählt unbegrenzt hoch, die Zelle zeigt ihn modulo der Länge des Satzes. |

| Stileigenschaft | Standard | Bedeutung |
|---|---|---|
| `frames` | `auto` | Die Zeichen, die es durchläuft: `auto` und `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) oder `ascii`. |

Seine eigenen Werte werden nach der Konstruktion zugewiesen (`spinner.interval = 0`), nicht als Schlüsselwörter übergeben.

## Siehe auch

- [`Spinner` in der Bibliotheksreferenz](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md) für Arbeit, deren Länge bekannt ist
- [Timer](timer.md), der auf derselben Uhr läuft
