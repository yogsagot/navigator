<!-- source: 2d50aa797923 -->
# DateButton

`▐↓▌` við hlið dagsetningarlínu, og `Calendar` sem hann fellir niður: `TCalendarView` úr Turbo Vision með bendli sem
velur. Hnappurinn les línuna sína eftir `date_format`, opnast á þeim degi (eða í dag) og skrifar valinn dag aftur
inn með sama rithætti. [DateField](date-field.md) er yfirskrift, lína og þessi hnappur í einu.

![Dagsetningarlína með dagatalið fellt niður, á mars 2026](../../en/widgets/shots/date-button.svg)

## Í ívafi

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

`link` nefnir línuna sem hnappurinn les og fyllir. Alt+Down í línunni fellir dagatalið niður, eins og smellur á
hnappinn gerir.

## Í Python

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

`button.open()` fellir dagatalið niður úr kóða; það skilar `Calendar`, eða `None` þegar línan getur ekki tekið við
dagsetningu.

## Calendar

Dagatalið sýnir mánuð: mánuðinn og árið milli tveggja örva í efstu línu, heiti vikudaganna, sex vikur, og undir þeim
daginn undir bendlinum ritaðan eftir `date_format` -- það sem val mun skrifa. Vikur hefjast á mánudegi
(`first_weekday`, eða `CalendarView.default_first_weekday` fyrir öll dagatöl). Smellur á mánuðinn eða árið fellir
niður lista yfir þau. `CalendarView` er sama hnitanetið án ramma, fyrir eigin glugga.

| Eiginleiki `CalendarView` | Sjálfgefið | Hvað hann er |
|---|---|---|
| `day` | `2000-01-01` | Dagurinn undir bendlinum; mánuðurinn sem sést er mánuður hans. |
| `first_weekday` | `0` | Vikudagur fyrsta dálksins: 0 er mánudagur, 6 er sunnudagur. |
| `date_format` | `""` | Hvernig línan undir vikunum ritar daginn; tómt, engin slík lína. |
| `system` | `"gregorian"` | Tímatalið sem hnitanetið er í, lykill í `navml.calendars.SYSTEMS`. |
| `label` | `""` | Tímatalið sem línan undir vikunum ritar daginn í. |
| `compact` | `False` | Aðeins vikurnar sem mánuðurinn hefur, rituð lína beint undir þeim. |

## Eiginleikar

| Eiginleiki | Sjálfgefið | Hvað hann er |
|---|---|---|
| `link` | `None` | Línan sem hnappurinn les og fyllir. |
| `date_format` | `"%d-%m-%Y"` | Hvernig línan ritar dagsetningu, með sniðtáknum `strftime`. |

## Lyklar

Í línunni:

| Lykill | Hvað hann gerir |
|---|---|
| Alt+Down | Fellir dagatalið niður |
| Up, Down | Breytir dagsetningunni um það sæti sem er undir innsetningarbendlinum |

Í dagatalinu:

| Lykill | Hvað hann gerir |
|---|---|
| Left, Right, Up, Down | Einn dagur, ein vika |
| PgUp, PgDn | Einn mánuður |
| Ctrl+PgUp, Ctrl+PgDn | Eitt ár |
| Home, End | Fyrsti og síðasti dagur mánaðarins |
| T | Í dag |
| M, Y | Fellir niður lista yfir mánuði eða ár |
| Tab, Shift+Tab | Milli daganna, mánaðarins og ársins |
| Enter, Space | Velur daginn: hann fer inn í línuna |
| Esc | Lokar og skilur línuna eftir eins og hún var |

Smellur á dag velur hann; smellur á ör, eða músarhjólið, flettir mánuðinum.

## Sjá einnig

- [`DateButton` í uppflettiriti forritasafns](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md),
  [HistoryList](history-list.md)
- [Svargluggar og stýringar](../09-dialogs-and-controls.md)
