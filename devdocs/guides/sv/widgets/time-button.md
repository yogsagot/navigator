<!-- source: 5f9aca1879be -->
# TimeButton

`▐↓▌` bredvid en tidsrad, och den `TimePicker` den fäller ut: en liten urtavla med timmar, minuter och sekunder sida vid
sida och en pil över och under var och en. Knappen läser sin rad enligt `time_format`, öppnar på den tiden (eller nu)
och skriver tillbaka den valda tiden med samma stavning. Ett [TimeField](time-field.md) är en rubrik, en rad och den
här knappen i ett.

![En tidsrad med sin tidsväljare utfälld på 09:30:00](../../en/widgets/shots/time-button.svg)

## I märkspråket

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

`link` anger raden som knappen läser och fyller. Alt+Down på raden fäller ut tidsväljaren, precis som ett klick på
knappen.

## I Python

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

`button.open()` fäller ut tidsväljaren från kod; den returnerar `TimePicker`, eller `None` när raden inte kan ta emot en
tid.

## TimePicker

| Egenskap i `TimePicker` | Standard | Vad det är |
|---|---|---|
| `values` | `(0, 0, 0)` | Timmar, minuter och sekunder, alltid i 24-timmarsformat. |
| `column` | `0` | Vilken av dem tangenterna stegar: 0, 1 eller 2. |
| `seconds` | `True` | Om sekunderna visas och stegas. |
| `twelve` | `False` | Om timmen visas från 1 till 12, med en `am`/`pm`-kolumn sist. |

Knappen sätter `seconds` och `twelve` utifrån sitt format: `%S` visar sekunderna, `%p` kolumnen `am`/`pm`.

## Egenskaper

| Egenskap | Standard | Vad det är |
|---|---|---|
| `link` | `None` | Raden som knappen läser och fyller. |
| `time_format` | `"%H:%M:%S"` | Hur raden stavar en tid, i `strftime`s direktiv. |

## Tangenter

På raden:

| Tangent | Vad den gör |
|---|---|
| Alt+Down | Fäll ut tidsväljaren |
| Up, Down | Stega tiden med den position som står under textmarkören |

I tidsväljaren:

| Tangent | Vad den gör |
|---|---|
| Left, Right, Tab, Shift+Tab | Välj timmar, minuter eller sekunder |
| Up, Down | Stega den valda med ett, runt från början igen |
| PgUp, PgDn | Stega den med tio |
| två siffror | Sätt den och gå vidare till nästa |
| N | Nu |
| A, P | Förmiddag eller eftermiddag, på en 12-timmarstavla |
| Enter | Välj: tiden förs in på raden |
| Esc | Stäng och lämna raden som den var |

Ett klick på ett tal väljer det, ett klick på `▲` eller `▼` stegar det, och mushjulet över ett tal stegar just det.

## Se även

- [`TimeButton` i biblioteksreferensen](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [Dialogrutor och kontroller](../09-dialogs-and-controls.md)
