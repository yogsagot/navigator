<!-- source: 78e589ee2582 -->
# ProgressBar

Riba, mis täitub töö edenedes: `value` `total`-ist, joonistatud DOS Navigatori näidiku märkidega, valmis osa `█`-ga
ja ülejäänu `▒`-ga. See on nii pikk, kui selle paigutaja ütleb; protsendi või loenduse selle kõrvale kirjutate ise.

![Faile kopeeriv dialoogiaken, riba kahe viiendiku ulatuses täis ja selle all 40%](../../en/widgets/shots/progress-bar.svg)

## Märgistuses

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

Siduge `value` ja `total` sellega, mis tööd loendab; riba joonistatakse uuesti, kui kumbki muutub.

## Pythonis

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

Lõimes tehtav töö annab aru tavalistesse väljadesse; kopeerige need väärtusesse `value` sündmustsüklis (taimeriga või
postitatud sündmusega), mitte kunagi lõimest endast.

## Omadused

| Omadus | Vaikimisi | Mis see on |
|---|---|---|
| `value` | `0` | Kui kaugele töö on jõudnud. |
| `total` | `0` | Kui kaugele see ulatub. `0` või vähem on töö, milles pole midagi, ja seda näidatakse valmisolevana. |
| `fraction` | arvutatud | Kui palju on tehtud, 0 kuni 1. |
| `percent` | arvutatud | Täisprotsent, allapoole ümardatud: 100 ainult siis, kui töö on lõpetatud. |

| Stiiliomadus | Vaikimisi | Mis see on |
|---|---|---|
| `chars` | `dos` | Märgid: `dos` (`█▒`) või `ascii` (`#.`). |
| `::done` osa | vidina stiil | Valmis osa, et stiilileht saaks selle ülejäänust erinevalt värvida. |

Selle kõrgus on vaikimisi üks rida. Kui sellel pole oma `tooltip`-i, näitab hiire hoidmine selle kohal täpselt, kui
palju on tehtud, kui palju kokku ja mis on jäänud.

## Vaata ka

- [`ProgressBar` teegi teatmikus](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- [Spinner](spinner.md) töö jaoks, mille lõppu ei saa ette öelda
- [Sündmustsükkel](../02-event-loop.md) lõimest aru andmise kohta
