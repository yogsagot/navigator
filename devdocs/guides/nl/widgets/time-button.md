<!-- source: 5f9aca1879be -->
# TimeButton

De `▐↓▌` naast een tijdregel, en de `TimePicker` die hij openklapt: een kleine klokwijzerplaat met de uren, minuten en
seconden naast elkaar en een pijl boven en onder elk. De knop leest zijn regel volgens `time_format`, opent op die
tijd (of nu), en schrijft de gekozen tijd in dezelfde schrijfwijze terug. Een [TimeField](time-field.md) is een
opschrift, een regel en deze knop in één.

![Een tijdregel met de kiezer opengeklapt op 09:30:00](../../en/widgets/shots/time-button.svg)

## In opmaak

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

`link` noemt de regel die de knop leest en vult. Alt+Down in de regel klapt de kiezer open, zoals een klik op de knop
doet.

## In Python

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

`button.open()` klapt de kiezer open vanuit code; het geeft de `TimePicker` terug, of `None` wanneer de regel geen
tijd kan bevatten.

## De TimePicker

| Eigenschap van `TimePicker` | Standaard | Wat het is |
|---|---|---|
| `values` | `(0, 0, 0)` | De uren, minuten en seconden, altijd in 24 uur. |
| `column` | `0` | Welke ervan de toetsen verzetten: 0, 1 of 2. |
| `seconds` | `True` | Of de seconden getoond en verzet worden. |
| `twelve` | `False` | Of het uur als 1 tot 12 getoond wordt, met als laatste een kolom `am`/`pm`. |

De knop stelt `seconds` en `twelve` in naar zijn formaat: `%S` toont de seconden, `%p` de kolom `am`/`pm`.

## Eigenschappen

| Eigenschap | Standaard | Wat het is |
|---|---|---|
| `link` | `None` | De regel die de knop leest en vult. |
| `time_format` | `"%H:%M:%S"` | Hoe de regel een tijd schrijft, in de directieven van `strftime`. |

## Toetsen

In de regel:

| Toets | Wat het doet |
|---|---|
| Alt+Down | De kiezer openklappen |
| Up, Down | De tijd verzetten in het deel onder de invoegpositie |

In de kiezer:

| Toets | Wat het doet |
|---|---|
| Left, Right, Tab, Shift+Tab | De uren, minuten of seconden kiezen |
| Up, Down | Het gekozen deel met één verzetten, rondlopend |
| PgUp, PgDn | Het met tien verzetten |
| twee cijfers | Het instellen, en doorgaan naar het volgende |
| N | Nu |
| A, P | Voormiddag of namiddag, op een wijzerplaat van 12 uur |
| Enter | Kiezen: de tijd gaat in de regel |
| Esc | Sluiten, de regel blijft zoals hij was |

Een klik op een getal kiest het, een klik op de `▲` of `▼` verzet het, en het wieltje boven een getal verzet dat
getal.

## Zie ook

- [`TimeButton` in de bibliotheekreferentie](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [Dialoogvensters en besturingselementen](../09-dialogs-and-controls.md)
