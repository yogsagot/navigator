<!-- source: b45439e2b546 -->
# Spinner

Vienas langelis, kuris sukasi, kol vyksta darbas: darbui, kurio pabaigos neįmanoma numatyti, kad langelis su užrašu
*Reading file* neatrodytų kaip pakibusi programa. Jis pats juda toliau kas `interval` milisekundžių, kol yra ekrane.

![Failą skaitantis langelis, šalia pranešimo besisukantis suktukas](../../en/widgets/shots/spinner.svg)

## Žymėjime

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

## Python kalba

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

Jis pradeda suktis, kai prijungiamas, ir sustoja, kai pašalinamas: nieko nereikia paleisti ar stabdyti rankomis.
Nustatykite `interval` į `0`, kad jis sustotų, arba paslėpkite jį (`visible`), kai darbas baigtas.

## Savybės

| Savybė | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `interval` | `100` | Milisekundės tarp kadrų; `0` ar mažiau jį sustabdo. |
| `frame` | `0` | Kuris kadras rodomas; jis didėja be galo, o langelis rodo jį moduliu rinkinio ilgio. |

| Stiliaus savybė | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `frames` | `auto` | Simboliai, per kuriuos jis sukasi: `auto` ir `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) arba `ascii`. |

Jo paties reikšmės priskiriamos po sukūrimo (`spinner.interval = 0`), o ne perduodamos kaip raktiniai argumentai.

## Taip pat žr.

- [`Spinner` bibliotekos žinyne](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md) – darbui, kurio trukmė žinoma
- [Timer](timer.md), veikiantis pagal tą patį laikrodį
