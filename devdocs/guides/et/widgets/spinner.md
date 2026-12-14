<!-- source: b45439e2b546 -->
# Spinner

Üks lahter, mis pöörleb, kuni töö käib: töö jaoks, mille lõppu ei saa ette öelda, et kast tekstiga *Faili lugemine*
ei näeks välja nagu hangunud programm. See liigub ise edasi iga `interval` millisekundi järel, kuni see on ekraanil.

![Faili lugev kast, mille teate kõrval pöörleb spinner](../../en/widgets/shots/spinner.svg)

## Märgistuses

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

## Pythonis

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

See hakkab pöörlema, kui see paigaldatakse, ja jääb seisma, kui see eemaldatakse: käsitsi pole midagi vaja käivitada
ega peatada. Seadke `interval` väärtusele `0`, et see seisma panna, või peitke see (`visible`), kui töö on tehtud.

## Omadused

| Omadus | Vaikimisi | Mis see on |
|---|---|---|
| `interval` | `100` | Millisekundid kaadrite vahel; `0` või vähem paneb selle seisma. |
| `frame` | `0` | Milline kaader on näha; see loeb lõputult üles, lahter näitab seda jäägina komplekti pikkusega jagamisel. |

| Stiiliomadus | Vaikimisi | Mis see on |
|---|---|---|
| `frames` | `auto` | Märgid, mille kaudu see pöörleb: `auto` ja `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) või `ascii`. |

Selle enda väärtused omistatakse pärast konstrueerimist (`spinner.interval = 0`), neid ei anta võtmesõnadena.

## Vaata ka

- [`Spinner` teegi teatmikus](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md) töö jaoks, mille pikkus on teada
- [Timer](timer.md), mis töötab sama kella järgi
