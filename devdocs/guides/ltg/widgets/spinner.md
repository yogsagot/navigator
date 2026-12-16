<!-- source: b45439e2b546 -->
# Spinner

Vīna šyuna, kas grīžās, cikom īt dorbs: dorbam, kura beigys navar pasaceit īprīkš, kab lūdzeņš ar viestu *Lasa failu* naizaskatātu piec pakuorušuos programys. Jis īt iz prīkšu pats, ik piec `interval` milisekundem, cikom jis ir ekranā.

![Lūdzeņš, kas lasa failu, i blokus juo viestam grīžās Spinner](../../en/widgets/shots/spinner.svg)

## Īzeimēšonā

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

## Python kodā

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

Jis suoc grīztīs, kod tiek pīmontāts, i beidz, kod tiek nūjimts: ar rūku nikas nav juoīslādz voi juoizslādz. Īstatit `interval` iz `0`, kab jis stuovātu mīrā, voi paslēpit jū (`visible`), kod dorbs ir padareits.

## Eipašeibys

| Eipašeiba | Nūklusiejums | Kas tys ir |
|---|---|---|
| `interval` | `100` | Milisekundis storp kadrim; `0` voi mozuok jū aptur. |
| `frame` | `0` | Kurs kadrs tiek ruodeits; jis skaita iz augšu bez gola, šyuna ruoda jū piec moduļa nu kūpys garuma. |

| Stila eipašeiba | Nūklusiejums | Kas tys ir |
|---|---|---|
| `frames` | `auto` | Zeimis, caur kurom jis grīžās: `auto` i `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) voi `ascii`. |

Juo pošys vierteibys tiek pīškiertys piec izveidis (`spinner.interval = 0`), a na padūtys kai atslāgvuordi.

## Verīs ari

- [`Spinner` bibliotekys rūkysgruomotā](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md) dorbam, kura garums ir zynoms
- [Timer](timer.md), kas īt piec tuo poša pulksteņa
