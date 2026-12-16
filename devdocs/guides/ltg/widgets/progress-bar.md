<!-- source: 78e589ee2582 -->
# ProgressBar

Jūsla, kura pīsapylda, kai dorbs teik padareits: `value` nu `total`, zeimāta ar DOS Navigator mārītuoja zeimem, `█` padareitajai daļai i `▒` puorejai. Jei ir tik gara, kaidu jū pasoka tys, kas jū nūlik; procentus voi skaitu blokus raksteit jums pošim.

![Dialogs, kas kopej failus, juo jūsla divom pīktuom pylna i zam juos 40%](../../en/widgets/shots/progress-bar.svg)

## Īzeimēšonā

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

Pīsaistit `value` i `total` tam, kas skaita dorbu; jūsla puorzeimejās, kod mainuos kurs nu jim.

## Python kodā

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

Dorbs, kū dora pavadīnī, ziņoj vīnkuoršūs laukūs; puorkopejit jūs iz `value` ciklā (ar taimeri voi nūsyuteitu nūtykumu), nikod nu poša pavadīna.

## Eipašeibys

| Eipašeiba | Nūklusiejums | Kas tys ir |
|---|---|---|
| `value` | `0` | Cik tuoli dorbs ir tics. |
| `total` | `0` | Cik tuoli tys īt. `0` voi mozuok ir dorbs bez nikuo, paruodeits kai padareits. |
| `fraction` | aprēķinuots | Cik padareits, nu 0 da 1. |
| `percent` | aprēķinuots | Vasali procenti, nūapoļuoti iz zamu: 100 viņ tod, kod dorbs pabeigts. |

| Stila eipašeiba | Nūklusiejums | Kas tys ir |
|---|---|---|
| `chars` | `dos` | Zeimis: `dos` (`█▒`) voi `ascii` (`#.`). |
| `::done` daļa | lūgreika stils | Padareituo daļa, kab stilu lopa tū varātu nūkruosuot cytaiž nakai puorejū. |

Juos augstums piec nūklusiejuma ir vīna rinda. Ka jai nav sova `tooltip`, pelis apturiešona iz juos ruoda, cik tīši ir padareits, nu cik, i kas vēļ palics.

## Verīs ari

- [`ProgressBar` bibliotekys rūkysgruomotā](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- [Spinner](spinner.md) dorbam, kura beigys navar pasaceit
- [Nūtykumu cikls](../02-event-loop.md), kai ziņuot nu pavadīna
