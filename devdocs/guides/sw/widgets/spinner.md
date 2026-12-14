<!-- source: b45439e2b546 -->
# Spinner

Seli moja inayozunguka wakati kazi inaendelea: kwa kazi ambayo mwisho wake hauwezi kujulikana, ili kisanduku kinachosema *Inasoma faili* kisionekane kama programu iliyokwama. Husonga yenyewe, kila milisekunde `interval`, wakati iko kwenye skrini.

![Kisanduku kikisoma faili, spinner ikizunguka kando ya ujumbe wake](../../en/widgets/shots/spinner.svg)

## Katika markup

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

## Katika Python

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

Huanza kuzunguka inapopachikwa (mount) na husimama inapoondolewa: hakuna cha kuanzisha wala kusimamisha kwa mkono. Weka `interval` kuwa `0` ili isimame tuli, au ifiche (`visible`) kazi ikishamalizika.

## Sifa

| Sifa | Chaguomsingi | Ni nini |
|---|---|---|
| `interval` | `100` | Milisekunde kati ya fremu; `0` au chini yake huisimamisha tuli. |
| `frame` | `0` | Fremu ipi inaonyeshwa; huhesabu juu milele, seli huionyesha modulo urefu wa seti. |

| Sifa ya mtindo | Chaguomsingi | Ni nini |
|---|---|---|
| `frames` | `auto` | Herufi inazozunguka nazo: `auto` na `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) au `ascii`. |

Thamani zake yenyewe hupewa baada ya kuundwa (`spinner.interval = 0`), si kupitishwa kama maneno makuu.

## Tazama pia

- [`Spinner` katika marejeo ya maktaba](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md) kwa kazi ambayo urefu wake unajulikana
- [Timer](timer.md), inayoendeshwa kwa saa ileile
