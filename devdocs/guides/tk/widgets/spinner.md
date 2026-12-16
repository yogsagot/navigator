<!-- source: b45439e2b546 -->
# Spinner

Iş dowam edýärkä aýlanýan bir öýjük: soňunyň haçan boljagyny aýdyp bolmaýan iş üçin, *Reading file* diýýän gutynyň
asylyp galan programma ýaly görünmezligi üçin. Ol ekranda bolan wagty her `interval` millisekuntda özbaşdak öňe
geçýär.

![Faýl okaýan guty, habarynyň ýanynda aýlanýan spinner](../../en/widgets/shots/spinner.svg)

## Belgilemede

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

## Python-da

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

Ol goşulanda (mount) aýlanyp başlaýar we aýrylanda durýar: el bilen başlatmaly ýa-da saklamaly zat ýok. Ony saklamak
üçin `interval`-y `0` ediň ýa-da iş gutarandan soň ony gizläň (`visible`).

## Häsiýetler

| Häsiýet | Adaty baha | Näme |
|---|---|---|
| `interval` | `100` | Kadrlaryň arasyndaky millisekuntlar; `0` ýa-da ondan az ony saklaýar. |
| `frame` | `0` | Haýsy kadryň görkezilýändigi; ol hemişe artýar, öýjük ony toplumyň uzynlygy boýunça modul bilen görkezýär. |

| Stil häsiýeti | Adaty baha | Näme |
|---|---|---|
| `frames` | `auto` | Onuň aýlanyp geçýän nyşanlary: `auto` we `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) ýa-da `ascii`. |

Onuň öz bahalary açar sözli argumentler hökmünde berilmän, gurlandan soň bellenýär (`spinner.interval = 0`).

## Şeýle hem serediň

- [`Spinner` kitaphana salgylanmasynda](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- Uzynlygy belli iş üçin [ProgressBar](progress-bar.md)
- Şol bir sagatda işleýän [Timer](timer.md)
