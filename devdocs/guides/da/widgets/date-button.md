<!-- source: 2d50aa797923 -->
# DateButton

`▐↓▌` ved siden af en datolinje og den `Calendar`, den folder ud: Turbo Visions `TCalendarView` med en markør, der
vælger. Knappen læser sin linje efter `date_format`, åbner på den dag (eller i dag) og skriver den valgte dag tilbage
i samme stavemåde. Et [DateField](date-field.md) er en tekst, en linje og denne knap i ét.

![En datolinje med sin kalender foldet ud, på marts 2026](../../en/widgets/shots/date-button.svg)

## I markup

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

`link` navngiver den linje, knappen læser og udfylder. Alt+Down i linjen folder kalenderen ud, ligesom et klik på
knappen gør.

## I Python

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

`button.open()` folder kalenderen ud fra kode; den returnerer `Calendar`, eller `None`, når linjen ikke kan tage en
dato.

## Kalenderen

Kalenderen viser en måned: måneden og året mellem to pile på øverste række, ugedagenes navne, seks uger og under dem
dagen under markøren stavet efter `date_format` -- det, et valg vil skrive. Ugerne begynder mandag (`first_weekday`,
eller `CalendarView.default_first_weekday` for alle kalendere). Et klik på måneden eller året folder en liste over dem
ud. `CalendarView` er det samme gitter uden rammen, til et vindue for sig.

| `CalendarView`-egenskab | Standard | Hvad den er |
|---|---|---|
| `day` | `2000-01-01` | Dagen under markøren; den viste måned er dens måned. |
| `first_weekday` | `0` | Første kolonnes ugedag: 0 er mandag, 6 er søndag. |
| `date_format` | `""` | Hvordan rækken under ugerne staver dagen; tom, ingen sådan række. |
| `system` | `"gregorian"` | Den kalender, gitteret er i, en nøgle i `navml.calendars.SYSTEMS`. |
| `label` | `""` | Den kalender, rækken under ugerne staver dagen i. |
| `compact` | `False` | Kun de uger, måneden har, med den stavede række lige under dem. |

## Egenskaber

| Egenskab | Standard | Hvad den er |
|---|---|---|
| `link` | `None` | Den linje, knappen læser og udfylder. |
| `date_format` | `"%d-%m-%Y"` | Hvordan linjen staver en dato, i `strftime`'s direktiver. |

## Taster

I linjen:

| Tast | Hvad den gør |
|---|---|
| Alt+Down | Fold kalenderen ud |
| Up, Down | Gå datoen et skridt frem eller tilbage efter den plads, der er under caret |

I kalenderen:

| Tast | Hvad den gør |
|---|---|
| Left, Right, Up, Down | En dag, en uge |
| PgUp, PgDn | En måned |
| Ctrl+PgUp, Ctrl+PgDn | Et år |
| Home, End | Månedens første og sidste dag |
| T | I dag |
| M, Y | Fold listen over måneder eller år ud |
| Tab, Shift+Tab | Mellem dagene, måneden og året |
| Enter, Space | Vælg dagen: den kommer ind i linjen |
| Esc | Luk og lad linjen være, som den var |

Et klik på en dag vælger den; et klik på en pil, eller musehjulet, skifter måned.

## Se også

- [`DateButton` i biblioteksreferencen](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md),
  [HistoryList](history-list.md)
- [Dialogbokse og kontrolelementer](../09-dialogs-and-controls.md)
