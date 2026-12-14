<!-- source: b45439e2b546 -->
# Spinner

O celulă care se învârte cât timp lucrul continuă: pentru o lucrare al cărei sfârșit nu poate fi prevăzut, astfel încât
o casetă care spune *Reading file* să nu pară un program blocat. Avansează singur, la fiecare `interval` milisecunde,
cât timp se află pe ecran.

![O casetă care citește un fișier, cu un indicator de activitate care se învârte lângă mesajul ei](../../en/widgets/shots/spinner.svg)

## În marcaj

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

## În Python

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

Începe să se învârtă când este montat și se oprește când este eliminat: nu trebuie pornit sau oprit manual. Setați
`interval` la `0` pentru a-l opri pe loc sau ascundeți-l (`visible`) odată ce lucrul s-a terminat.

## Proprietăți

| Proprietate | Implicit | Ce este |
|---|---|---|
| `interval` | `100` | Milisecunde între cadre; `0` sau mai puțin îl oprește pe loc. |
| `frame` | `0` | Ce cadru se afișează; crește la nesfârșit, iar celula îl arată modulo lungimea setului. |

| Proprietate de stil | Implicit | Ce este |
|---|---|---|
| `frames` | `auto` | Caracterele prin care se învârte: `auto` și `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) sau `ascii`. |

Valorile sale proprii se atribuie după construire (`spinner.interval = 0`), nu se transmit ca argumente cu nume.

## Vedeți și

- [`Spinner` în referința bibliotecii](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md), pentru o lucrare a cărei lungime este cunoscută
- [Timer](timer.md), care rulează pe același ceas
