<!-- source: 78e589ee2582 -->
# ProgressBar

Juosta, kuri pildosi atliekant darbą: `value` iš `total`, piešiama DOS Navigator matuoklio simboliais: `█` atliktai
daliai ir `▒` likusiai. Ji tokio ilgio, kokį nurodo ją išdėstantis; procentus ar skaičių šalia jos rašote patys.

![Failus kopijuojantis dialogo langas: jo juosta užpildyta dviem penktadaliais, po ja – 40%](../../en/widgets/shots/progress-bar.svg)

## Žymėjime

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

Susiekite `value` ir `total` su tuo, kas skaičiuoja darbą; juosta perpiešiama, kai pasikeičia kuri nors iš jų.

## Python kalba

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

Gijoje atliekamas darbas praneša apie eigą paprastais laukais; nukopijuokite juos į `value` įvykių cikle (laikmačiu
arba išsiųstu įvykiu), niekada ne iš pačios gijos.

## Savybės

| Savybė | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `value` | `0` | Kiek darbo jau atlikta. |
| `total` | `0` | Kiek jo iš viso. `0` ar mažiau – darbas, kuriame nieko nėra, rodomas kaip atliktas. |
| `fraction` | apskaičiuojama | Kokia dalis atlikta, nuo 0 iki 1. |
| `percent` | apskaičiuojama | Sveiki procentai, suapvalinti žemyn: 100 tik pabaigus. |

| Stiliaus savybė | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `chars` | `dos` | Simboliai: `dos` (`█▒`) arba `ascii` (`#.`). |
| `::done` dalis | valdiklio stilius | Atlikta dalis, kad stilių lapas galėtų ją nuspalvinti kitaip nei likusią. |

Numatytasis jos aukštis – viena eilutė. Jei ji neturi savo `tooltip`, palaikius ant jos pelę rodoma, kiek tiksliai
atlikta, iš kiek ir kiek liko.

## Taip pat žr.

- [`ProgressBar` bibliotekos žinyne](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- [Spinner](spinner.md) darbui, kurio pabaigos negalima numatyti
- [Įvykių ciklas](../02-event-loop.md) apie pranešimą iš gijos
