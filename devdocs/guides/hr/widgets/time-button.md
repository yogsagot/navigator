<!-- source: 5f9aca1879be -->
# TimeButton

`▐↓▌` pokraj retka s vremenom i `TimePicker` koji on spušta: malen brojčanik sa satima, minutama i sekundama jedno
pokraj drugoga i strelicom iznad i ispod svakoga. Gumb čita svoj redak prema `time_format`, otvara se na tom vremenu
(ili sadašnjem) i upisuje odabrano vrijeme natrag u istom zapisu. [TimeField](time-field.md) je natpis, redak i ovaj
gumb u jednom.

![Redak s vremenom i spuštenim biračem vremena na 09:30:00](../../en/widgets/shots/time-button.svg)

## U označavanju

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

`link` imenuje redak koji gumb čita i ispunjava. Alt+Down u retku spušta birač vremena, kao i klik na gumb.

## U Pythonu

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

`button.open()` spušta birač vremena iz koda; vraća `TimePicker`, ili `None` kad redak ne može primiti vrijeme.

## TimePicker

| Svojstvo `TimePicker` | Zadano | Što je |
|---|---|---|
| `values` | `(0, 0, 0)` | Sati, minute i sekunde, uvijek u 24-satnom zapisu. |
| `column` | `0` | Koje od njih tipke mijenjaju: 0, 1 ili 2. |
| `seconds` | `True` | Prikazuju li se i mijenjaju sekunde. |
| `twelve` | `False` | Prikazuje li se sat od 1 do 12, sa stupcem `am`/`pm` na kraju. |

Gumb postavlja `seconds` i `twelve` prema svojem formatu: `%S` prikazuje sekunde, `%p` stupac `am`/`pm`.

## Svojstva

| Svojstvo | Zadano | Što je |
|---|---|---|
| `link` | `None` | Redak koji gumb čita i ispunjava. |
| `time_format` | `"%H:%M:%S"` | Kako redak zapisuje vrijeme, direktivama funkcije `strftime`. |

## Tipke

U retku:

| Tipka | Što radi |
|---|---|
| Alt+Down | Spušta birač vremena |
| Up, Down | Mijenja vrijeme za mjesto pod pokazivačem teksta |

U biraču vremena:

| Tipka | Što radi |
|---|---|
| Left, Right, Tab, Shift+Tab | Odabire sate, minute ili sekunde |
| Up, Down | Mijenja odabrano za jedan, s prelaskom na početak |
| PgUp, PgDn | Mijenja ga za deset |
| dvije znamenke | Postavljaju ga i prelaze na sljedeće |
| N | Sada |
| A, P | Prijepodne ili poslijepodne, na 12-satnom brojčaniku |
| Enter | Odabire: vrijeme ide u redak |
| Esc | Zatvara, a redak ostaje kakav je bio |

Klik na broj odabire ga, klik na `▲` ili `▼` mijenja ga, a kotačić miša iznad broja mijenja taj broj.

## Vidi također

- [`TimeButton` u referentnom priručniku knjižnice](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [Dijaloški okviri i kontrole](../09-dialogs-and-controls.md)
