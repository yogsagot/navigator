<!-- source: 2d50aa797923 -->
# DateButton

De `▐↓▌` naast een datumregel, en de `Calendar` die hij openklapt: Turbo Vision's `TCalendarView` met een cursor die
kiest. De knop leest zijn regel volgens `date_format`, opent op die dag (of vandaag), en schrijft de gekozen dag in
dezelfde schrijfwijze terug. Een [DateField](date-field.md) is een opschrift, een regel en deze knop in één.

![Een datumregel met de kalender opengeklapt, op maart 2026](../../en/widgets/shots/date-button.svg)

## In opmaak

```nml
from navml.widgets.dialog.date_button import DateButton
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for

#: A date line and its calendar, laid out by hand.
StartDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Start"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~S~tarts on"
        link: day

    MaskedLine:
        id: day
        x: 13
        y: 2
        width: 12
        mask: mask_for("%d-%m-%Y")

    DateButton:
        id: picker
        x: 25
        y: 2
        width: 3
        height: 1
        link: day
        date_format: "%d-%m-%Y"
```

`link` noemt de regel die de knop leest en vult. Alt+Down in de regel klapt de kalender open, zoals een klik op de
knop doet.

## In Python

<!-- shot: 44x22 -->
```python
from navml.widgets.dialog.date_button import DateButton
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for


def example() -> Dialog:
    dialog = Dialog(title="Start", modal_width=40, modal_height=8)
    day = MaskedLine(parent=dialog, x=13, y=2, width=12, mask=mask_for("%d-%m-%Y"), value="15-03-2026")
    Label(parent=dialog, x=2, y=2, width=10, text="~S~tarts on", link=day)
    DateButton(parent=dialog, x=25, y=2, width=3, height=1, link=day, date_format="%d-%m-%Y")
    return dialog
```

`button.open()` klapt de kalender open vanuit code; het geeft de `Calendar` terug, of `None` wanneer de regel geen
datum kan bevatten.

## De Calendar

De kalender toont een maand: de maand en het jaar tussen twee pijlen op de bovenste rij, de namen van de weekdagen,
zes weken, en daaronder de dag onder de cursor geschreven volgens `date_format` -- wat kiezen zal schrijven. Weken
beginnen op maandag (`first_weekday`, of `CalendarView.default_first_weekday` voor elke kalender). Een klik op de
maand of het jaar klapt er een lijst van open. `CalendarView` is hetzelfde raster zonder kader, voor een eigen
venster.

| Eigenschap van `CalendarView` | Standaard | Wat het is |
|---|---|---|
| `day` | `2000-01-01` | De dag onder de cursor; de getoonde maand is zijn maand. |
| `first_weekday` | `0` | De weekdag van de eerste kolom: 0 is maandag, 6 is zondag. |
| `date_format` | `""` | Hoe de rij onder de weken de dag schrijft; leeg, geen zo'n rij. |
| `system` | `"gregorian"` | De kalender waarin het raster staat, een sleutel van `navml.calendars.SYSTEMS`. |
| `label` | `""` | De kalender waarin de rij onder de weken de dag schrijft. |
| `compact` | `False` | Alleen de weken die de maand heeft, de geschreven rij er direct onder. |

## Eigenschappen

| Eigenschap | Standaard | Wat het is |
|---|---|---|
| `link` | `None` | De regel die de knop leest en vult. |
| `date_format` | `"%d-%m-%Y"` | Hoe de regel een datum schrijft, in de directieven van `strftime`. |

## Toetsen

In de regel:

| Toets | Wat het doet |
|---|---|
| Alt+Down | De kalender openklappen |
| Up, Down | De datum verzetten in het deel onder de invoegpositie |

In de kalender:

| Toets | Wat het doet |
|---|---|
| Left, Right, Up, Down | Een dag, een week |
| PgUp, PgDn | Een maand |
| Ctrl+PgUp, Ctrl+PgDn | Een jaar |
| Home, End | De eerste en laatste dag van de maand |
| T | Vandaag |
| M, Y | De lijst met maanden of jaren openklappen |
| Tab, Shift+Tab | Tussen de dagen, de maand en het jaar |
| Enter, Space | De dag kiezen: hij gaat in de regel |
| Esc | Sluiten, de regel blijft zoals hij was |

Een klik op een dag kiest die; een klik op een pijl, of het wieltje, bladert de maand om.

## Zie ook

- [`DateButton` in de bibliotheekreferentie](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md),
  [HistoryList](history-list.md)
- [Dialoogvensters en besturingselementen](../09-dialogs-and-controls.md)
