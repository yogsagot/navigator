<!-- source: 5f9aca1879be -->
# TimeButton

`▐↓▌` ved siden af en tidslinje og den `TimePicker`, den folder ud: en lille urskive med timer, minutter og sekunder
side om side og en pil over og under hver. Knappen læser sin linje efter `time_format`, åbner på det klokkeslæt
(eller nu) og skriver det valgte klokkeslæt tilbage i samme stavemåde. Et [TimeField](time-field.md) er en tekst, en
linje og denne knap i ét.

![En tidslinje med sin vælger foldet ud på 09:30:00](../../en/widgets/shots/time-button.svg)

## I markup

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

`link` navngiver den linje, knappen læser og udfylder. Alt+Down i linjen folder vælgeren ud, ligesom et klik på
knappen gør.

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

`button.open()` folder vælgeren ud fra kode; den returnerer `TimePicker`, eller `None`, når linjen ikke kan tage et
klokkeslæt.

## TimePicker

| `TimePicker`-egenskab | Standard | Hvad den er |
|---|---|---|
| `values` | `(0, 0, 0)` | Timer, minutter og sekunder, altid i 24-timersformat. |
| `column` | `0` | Hvilken af dem tasterne ændrer: 0, 1 eller 2. |
| `seconds` | `True` | Om sekunderne vises og kan ændres. |
| `twelve` | `False` | Om timen vises fra 1 til 12 med en `am`/`pm`-kolonne til sidst. |

Knappen sætter `seconds` og `twelve` ud fra sit format: `%S` viser sekunderne, `%p` kolonnen `am`/`pm`.

## Egenskaber

| Egenskab | Standard | Hvad den er |
|---|---|---|
| `link` | `None` | Den linje, knappen læser og udfylder. |
| `time_format` | `"%H:%M:%S"` | Hvordan linjen staver et klokkeslæt, i `strftime`'s direktiver. |

## Taster

I linjen:

| Tast | Hvad den gør |
|---|---|
| Alt+Down | Fold vælgeren ud |
| Up, Down | Gå klokkeslættet et skridt frem eller tilbage efter den plads, der er under caret |

I vælgeren:

| Tast | Hvad den gør |
|---|---|
| Left, Right, Tab, Shift+Tab | Vælg timer, minutter eller sekunder |
| Up, Down | Ændr den valgte med én, rundt fra enden |
| PgUp, PgDn | Ændr den med ti |
| to cifre | Sæt den, og gå videre til den næste |
| N | Nu |
| A, P | Formiddag eller eftermiddag, på en 12-timers urskive |
| Enter | Vælg: klokkeslættet kommer ind i linjen |
| Esc | Luk og lad linjen være, som den var |

Et klik på et tal vælger det, et klik på `▲` eller `▼` ændrer det, og musehjulet over et tal ændrer netop det.

## Se også

- [`TimeButton` i biblioteksreferencen](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [Dialogbokse og kontrolelementer](../09-dialogs-and-controls.md)
