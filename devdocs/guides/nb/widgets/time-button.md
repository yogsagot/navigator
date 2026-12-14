<!-- source: 5f9aca1879be -->
# TimeButton

`▐↓▌` ved siden av en tidslinje, og `TimePicker` den folder ut: en liten urskive med timene, minuttene og sekundene side om side og en pil over og under hver. Knappen leser linjen sin etter `time_format`, åpner på det klokkeslettet (eller nå), og skriver det valgte klokkeslettet tilbake med samme skrivemåte. Et [TimeField](time-field.md) er en tekst, en linje og denne knappen i ett.

![En tidslinje med velgeren utfoldet på 09:30:00](../../en/widgets/shots/time-button.svg)

## I markering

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

`link` angir linjen knappen leser og fyller. Alt+Down i linjen folder ut velgeren, slik et klikk på knappen gjør.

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

`button.open()` folder ut velgeren fra kode; den returnerer `TimePicker`, eller `None` når linjen ikke kan ta et klokkeslett.

## TimePicker

| `TimePicker`-egenskap | Standard | Hva den er |
|---|---|---|
| `values` | `(0, 0, 0)` | Timene, minuttene og sekundene, alltid i 24-timersformat. |
| `column` | `0` | Hvilken av dem tastene endrer: 0, 1 eller 2. |
| `seconds` | `True` | Om sekundene vises og endres. |
| `twelve` | `False` | Om timen vises fra 1 til 12, med en `am`/`pm`-kolonne sist. |

Knappen setter `seconds` og `twelve` ut fra formatet sitt: `%S` viser sekundene, `%p` `am`/`pm`-kolonnen.

## Egenskaper

| Egenskap | Standard | Hva den er |
|---|---|---|
| `link` | `None` | Linjen knappen leser og fyller. |
| `time_format` | `"%H:%M:%S"` | Hvordan linjen skriver et klokkeslett, med `strftime`s direktiver. |

## Taster

I linjen:

| Tast | Hva den gjør |
|---|---|
| Alt+Down | Folder ut velgeren |
| Up, Down | Endrer klokkeslettet med plassen under skrivemerket |

I velgeren:

| Tast | Hva den gjør |
|---|---|
| Left, Right, Tab, Shift+Tab | Velger timene, minuttene eller sekundene |
| Up, Down | Endrer den valgte med én, rundt fra slutten til starten |
| PgUp, PgDn | Endrer den med ti |
| to sifre | Setter den, og går videre til neste |
| N | Nå |
| A, P | Formiddag eller ettermiddag, på en 12-timers urskive |
| Enter | Velger: klokkeslettet går inn i linjen |
| Esc | Lukker og lar linjen være som den var |

Et klikk på et tall velger det, et klikk på `▲` eller `▼` endrer det, og musehjulet over et tall endrer det.

## Se også

- [`TimeButton` i bibliotekreferansen](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [Dialogbokser og kontroller](../09-dialogs-and-controls.md)
