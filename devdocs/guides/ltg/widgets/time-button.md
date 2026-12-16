<!-- source: 5f9aca1879be -->
# TimeButton

`▐↓▌` blakus laika rindai i `TimePicker`, kuru jei izmat: mozs pulksteņa ciparneics ar stuņdem, minutem i sekundem blakus i bultu viers i zam kotrys. Poga nūlosa sovu rindu piec `time_format`, atsaver iz tuo laika (voi iz pošreizejuo) i īroksta izavielātū laiku atpakaļ tymā pošā pīrakstā. [TimeField](time-field.md) ir paraksts, rinda i itei poga vīnā.

![Laika rinda ar izmestu laika izvieli iz 09:30:00](../../en/widgets/shots/time-button.svg)

## Īzeimēšonā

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

`link` nūsauc rindu, kuru poga nūlosa i aizpylda. Alt+Down rindā izmat laika izvieli, taipat kai klikšķs iz pogys.

## Python kodā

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

`button.open()` izmat laika izvieli nu koda; jis atgrīž `TimePicker`, voi `None`, kod rinda navar pajimt laiku.

## TimePicker

| `TimePicker` eipašeiba | Nūklusiejums | Kas tys ir |
|---|---|---|
| `values` | `(0, 0, 0)` | Stuņdis, minutis i sekundis, vysod 24 stuņdu formā. |
| `column` | `0` | Kuru nu jūs maina tausteni: 0, 1 voi 2. |
| `seconds` | `True` | Voi sekundis teik ruodeitys i mainātys. |
| `twelve` | `False` | Voi stuņde teik ruodeita nu 1 da 12, ar `am`/`pm` kolonu pādejū. |

Poga īstota `seconds` i `twelve` piec sova formata: `%S` ruoda sekundis, `%p` -- `am`/`pm` kolonu.

## Eipašeibys

| Eipašeiba | Nūklusiejums | Kas tys ir |
|---|---|---|
| `link` | `None` | Rinda, kuru poga nūlosa i aizpylda. |
| `time_format` | `"%H:%M:%S"` | Kai rinda pīroksta laiku, `strftime` direktivuos. |

## Tausteni

Rindā:

| Tausteņs | Kū dora |
|---|---|
| Alt+Down | Izmat laika izvieli |
| Up, Down | Maina laiku par vīnu tymā daļā, kas ir zam teksta kursora |

Laika izvielē:

| Tausteņs | Kū dora |
|---|---|
| Left, Right, Tab, Shift+Tab | Izavieleit stuņdis, minutis voi sekundis |
| Up, Down | Maina izavielātū par vīnu, nu gola atsagrīžūt suokumā |
| PgUp, PgDn | Maina jū par desmit |
| divi cipari | Īstota jū i īt iz nuokamū |
| N | Pošreizejais laiks |
| A, P | Pyrms pusdīnys voi piec pusdīnys, 12 stuņdu ciparneicā |
| Enter | Izavieleit: laiks īīt rindā |
| Esc | Aiztaiseit, atstuojūt rindu taidu, kaida jei beja |

Klikšķs iz skaitļa jū izavielej, klikšķs iz `▲` voi `▼` jū maina, i pelis ritenis viers skaitļa maina tū.

## Verīs ari

- [`TimeButton` bibliotekys rūkysgruomotā](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [Dialogi i vadeiklys](../09-dialogs-and-controls.md)
