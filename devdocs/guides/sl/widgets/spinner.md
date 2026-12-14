<!-- source: b45439e2b546 -->
# Spinner

Ena celica, ki se vrti, dokler poteka delo: za delo, katerega konca ni mogoče predvideti, da okvir z napisom *Branje
datoteke* ne bi bil videti kot zamrznjen program. Naprej se pomika sam, vsakih `interval` milisekund, dokler je na
zaslonu.

![Okvir, ki bere datoteko, z vrtavko, ki se vrti ob sporočilu](../../en/widgets/shots/spinner.svg)

## V oznakah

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

## V Pythonu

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

Začne se vrteti, ko je vpet, in se ustavi, ko je odstranjen: ničesar ni treba zagnati ali ustaviti ročno. Nastavite
`interval` na `0`, da obstoji, ali ga skrijte (`visible`), ko je delo končano.

## Lastnosti

| Lastnost | Privzeto | Kaj je |
|---|---|---|
| `interval` | `100` | Milisekunde med sličicami; `0` ali manj ga ustavi. |
| `frame` | `0` | Katera sličica je prikazana; šteje navzgor v nedogled, celica pa jo prikaže po modulu dolžine nabora. |

| Slogovna lastnost | Privzeto | Kaj je |
|---|---|---|
| `frames` | `auto` | Znaki, skozi katere se vrti: `auto` in `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) ali `ascii`. |

Njegove lastne vrednosti se priredijo po konstrukciji (`spinner.interval = 0`), ne podajo se kot ključni argumenti.

## Glejte tudi

- [`Spinner` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md) za delo, katerega dolžina je znana
- [Timer](timer.md), ki teče na isti uri
