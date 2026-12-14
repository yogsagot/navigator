<!-- source: 5f9aca1879be -->
# TimeButton

`▐↓▌` de lângă o linie de oră și `TimePicker`-ul pe care îl desfășoară: un mic cadran cu orele, minutele și secundele unele lângă altele și câte o săgeată deasupra și dedesubtul fiecăruia. Butonul își citește linia după `time_format`, se deschide la acea oră (sau la ora curentă) și scrie înapoi ora aleasă în aceeași formă. Un [TimeField](time-field.md) este un titlu, o linie și acest buton laolaltă.

![O linie de oră cu selectorul de oră desfășurat la 09:30:00](../../en/widgets/shots/time-button.svg)

## În marcaj

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for
from navml.widgets.dialog.time_button import TimeButton

#: A time line and its picker, laid out by hand.
MeetingDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Meeting"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~B~egins at"
        link: hour

    MaskedLine:
        id: hour
        x: 13
        y: 2
        width: 10
        mask: mask_for("%H:%M:%S")

    TimeButton:
        id: picker
        x: 23
        y: 2
        width: 3
        height: 1
        link: hour
        time_format: "%H:%M:%S"
```

`link` numește linia pe care butonul o citește și o completează. Alt+Down în linie desfășoară selectorul, la fel ca un clic pe buton.

## În Python

<!-- shot: 44x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for
from navml.widgets.dialog.time_button import TimeButton


def example() -> Dialog:
    dialog = Dialog(title="Meeting", modal_width=40, modal_height=8)
    hour = MaskedLine(parent=dialog, x=13, y=2, width=10, mask=mask_for("%H:%M:%S"), value="09:30:00")
    Label(parent=dialog, x=2, y=2, width=10, text="~B~egins at", link=hour)
    TimeButton(parent=dialog, x=23, y=2, width=3, height=1, link=hour, time_format="%H:%M:%S")
    return dialog
```

`button.open()` desfășoară selectorul din cod; întoarce `TimePicker`-ul, sau `None` când linia nu poate primi o oră.

## TimePicker

| Proprietate `TimePicker` | Implicit | Ce este |
|---|---|---|
| `values` | `(0, 0, 0)` | Orele, minutele și secundele, întotdeauna în format de 24 de ore. |
| `column` | `0` | Care dintre ele sunt schimbate de taste: 0, 1 sau 2. |
| `seconds` | `True` | Dacă secundele sunt arătate și schimbate. |
| `twelve` | `False` | Dacă ora este arătată de la 1 la 12, cu o coloană `am`/`pm` la sfârșit. |

Butonul setează `seconds` și `twelve` după formatul său: `%S` arată secundele, `%p` coloana `am`/`pm`.

## Proprietăți

| Proprietate | Implicit | Ce este |
|---|---|---|
| `link` | `None` | Linia pe care butonul o citește și o completează. |
| `time_format` | `"%H:%M:%S"` | Cum scrie linia o oră, în directivele lui `strftime`. |

## Taste

În linie:

| Tastă | Ce face |
|---|---|
| Alt+Down | Desfășoară selectorul |
| Up, Down | Schimbă ora cu câte o unitate la poziția de sub cursorul de text |

În selector:

| Tastă | Ce face |
|---|---|
| Left, Right, Tab, Shift+Tab | Alege orele, minutele sau secundele |
| Up, Down | Schimbă cu unu pe cel ales, reluând de la capăt |
| PgUp, PgDn | Îl schimbă cu zece |
| două cifre | Îl setează și trec la următorul |
| N | Acum |
| A, P | Dimineața sau după-amiaza, pe un cadran de 12 ore |
| Enter | Alege: ora intră în linie |
| Esc | Închide, lăsând linia așa cum era |

Un clic pe un număr îl alege, un clic pe `▲` sau `▼` îl schimbă, iar rotița mouse-ului deasupra unui număr îl schimbă pe acela.

## Vedeți și

- [`TimeButton` în referința bibliotecii](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [Casete de dialog și controale](../09-dialogs-and-controls.md)
