<!-- source: b45439e2b546 -->
# Spinner

Lana egiten ari den bitartean biratzen duen gelaxka bakar bat: noiz amaituko den jakin ezin den lanetarako,
*Fitxategia irakurtzen* dioen koadro batek programa blokeatu baten itxurarik izan ez dezan. Bere kabuz aurrera egiten
du, `interval` milisegundoro, pantailan dagoen bitartean.

![Fitxategi bat irakurtzen ari den koadroa, biraka-adierazle bat mezuaren ondoan biraka](../../en/widgets/shots/spinner.svg)

## Markaketan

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

## Pythonen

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

Muntatzen denean hasten da biratzen eta kentzen denean gelditzen da: ez dago ezer eskuz abiarazi edo gelditu
beharrik. Ezarri `interval` balioa `0` geldirik uzteko, edo ezkutatu (`visible`) lana amaitutakoan.

## Propietateak

| Propietatea | Lehenetsia | Zer den |
|---|---|---|
| `interval` | `100` | Fotogramen arteko milisegundoak; `0` edo gutxiagok geldirik uzten du. |
| `frame` | `0` | Zein fotograma erakusten den; betiko gorantz zenbatzen du, eta gelaxkak multzoaren luzerarekiko modulua erakusten du. |

| Estilo-propietatea | Lehenetsia | Zer den |
|---|---|---|
| `frames` | `auto` | Biratzean erabiltzen dituen karaktereak: `auto` eta `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) edo `ascii`. |

Bere balioak eraiki ondoren esleitzen dira (`spinner.interval = 0`), ez gako-hitzezko argumentu gisa.

## Ikusi hauek ere

- [`Spinner` liburutegiaren erreferentzian](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md), luzera ezaguna duen lanerako
- [Timer](timer.md), erloju berarekin dabilena
