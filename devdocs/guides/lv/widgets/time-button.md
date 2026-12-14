<!-- source: 5f9aca1879be -->
# TimeButton

Poga `▐↓▌` blakus laika rindai un `TimePicker`, ko tā nolaiž: neliela pulksteņa ciparnīca ar stundām, minūtēm un
sekundēm blakus un bultiņu virs un zem katras. Poga nolasa savu rindu pēc `time_format`, atveras tajā laikā (vai
tagad) un ieraksta izvēlēto laiku atpakaļ tādā pašā pierakstā. [TimeField](time-field.md) ir paraksts, rinda un šī
poga vienā.

![Laika rinda ar nolaistu atlasītāju uz 09:30:00](../../en/widgets/shots/time-button.svg)

## Iezīmēšanā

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

`link` nosauc rindu, ko poga nolasa un aizpilda. Alt+Down rindā nolaiž atlasītāju, tāpat kā klikšķis uz pogas.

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

`button.open()` nolaiž atlasītāju no koda; tā atgriež `TimePicker` vai `None`, ja rindā nevar ierakstīt laiku.

## TimePicker

| `TimePicker` īpašība | Noklusējums | Kas tā ir |
|---|---|---|
| `values` | `(0, 0, 0)` | Stundas, minūtes un sekundes, vienmēr 24 stundu formātā. |
| `column` | `0` | Kuru no tām maina taustiņi: 0, 1 vai 2. |
| `seconds` | `True` | Vai sekundes tiek rādītas un mainītas. |
| `twelve` | `False` | Vai stunda tiek rādīta no 1 līdz 12, ar kolonnu `am`/`pm` pēdējo. |

Poga iestata `seconds` un `twelve` pēc sava formāta: `%S` parāda sekundes, `%p` -- kolonnu `am`/`pm`.

## Īpašības

| Īpašība | Noklusējums | Kas tā ir |
|---|---|---|
| `link` | `None` | Rinda, ko poga nolasa un aizpilda. |
| `time_format` | `"%H:%M:%S"` | Kā rinda raksta laiku, `strftime` direktīvās. |

## Taustiņi

Rindā:

| Taustiņš | Ko tas dara |
|---|---|
| Alt+Down | Nolaiž atlasītāju |
| Up, Down | Maina laiku par vietu zem teksta kursora |

Atlasītājā:

| Taustiņš | Ko tas dara |
|---|---|
| Left, Right, Tab, Shift+Tab | Izvēlas stundas, minūtes vai sekundes |
| Up, Down | Maina izvēlēto par vienu, pārejot pa apli |
| PgUp, PgDn | Maina to par desmit |
| divi cipari | Iestata to un pāriet uz nākamo |
| N | Tagad |
| A, P | Priekšpusdiena vai pēcpusdiena, 12 stundu ciparnīcā |
| Enter | Izvēlas: laiks nonāk rindā |
| Esc | Aizver, atstājot rindu tādu, kāda tā bija |

Klikšķis uz skaitļa to izvēlas, klikšķis uz `▲` vai `▼` to maina, un ritenītis virs skaitļa maina tieši to.

## Skatīt arī

- [`TimeButton` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [Dialogi un vadīklas](../09-dialogs-and-controls.md)
