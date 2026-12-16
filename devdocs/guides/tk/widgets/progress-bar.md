<!-- source: 78e589ee2582 -->
# ProgressBar

Iş ýerine ýetirildigiçe dolýan zolak: `total`-dan `value`, DOS Navigator-yň ölçeg nyşanlary bilen çyzylýar, ýerine ýetirilen bölek üçin `█` we galany üçin `▒`. Onuň uzynlygy ony ýerleşdirýäniň aýdyşy ýaly; ýanyndaky göterim ýa-da sany ýazmak size degişli.

![Faýllary göçürýän dialog penjiresi, onuň zolagy bäşden iki dolan we aşagynda 40%](../../en/widgets/shots/progress-bar.svg)

## Belgilemede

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

`value`-ny we `total`-y işi sanaýan zada baglaň; olaryň haýsy-da bolsa biri üýtgände zolak täzeden çyzylýar.

## Python-da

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

Akymda edilýän iş ýönekeý meýdanlara habar berýär; olary `value`-a sikliň üstünde göçüriň (taýmer ýa-da iberilen waka), hiç haçan akymyň özünden däl.

## Häsiýetler

| Häsiýet | Adaty baha | Näme |
|---|---|---|
| `value` | `0` | Işiň näçe öňe gidendigi. |
| `total` | `0` | Işiň näçä çenli gidýändigi. `0` ýa-da ondan az içinde hiç zat bolmadyk iş bolup, tamamlanan hökmünde görkezilýär. |
| `fraction` | hasaplanýar | Näçesiniň ýerine ýetirilendigi, 0-dan 1-e çenli. |
| `percent` | hasaplanýar | Aşak tegeleklenen bitin göterim: diňe tamamlananda 100. |

| Stil häsiýeti | Adaty baha | Näme |
|---|---|---|
| `chars` | `dos` | Nyşanlar: `dos` (`█▒`) ýa-da `ascii` (`#.`). |
| `::done` bölegi | widjetiň stili | Ýerine ýetirilen bölek, stil tablisasy ony galanyndan aýratyn reňklär ýaly. |

Onuň beýikligi adaty ýagdaýda bir setir. Özüniň `tooltip`-i bolmasa, syçany onuň üstünde saklamak näçesiniň näçeden ýerine ýetirilendigini we näçesiniň galandygyny takyk görkezýär.

## Şeýle hem serediň

- [`ProgressBar` kitaphana salgylanmasynda](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- Soňuny aýdyp bolmaýan iş üçin [Spinner](spinner.md)
- Akymdan habar bermek üçin [Wakalar sikli](../02-event-loop.md)
