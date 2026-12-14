<!-- source: 2d50aa797923 -->
# DateButton

Poga `▐↓▌` blakus datuma rindai un `Calendar`, ko tā nolaiž: Turbo Vision `TCalendarView` ar kursoru, kas izvēlas.
Poga nolasa savu rindu pēc `date_format`, atveras tajā dienā (vai šodien) un ieraksta izvēlēto dienu atpakaļ tādā
pašā pierakstā. [DateField](date-field.md) ir paraksts, rinda un šī poga vienā.

![Datuma rinda ar nolaistu kalendāru, 2026. gada martā](../../en/widgets/shots/date-button.svg)

## Iezīmēšanā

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

`link` nosauc rindu, ko poga nolasa un aizpilda. Alt+Down rindā nolaiž kalendāru, tāpat kā klikšķis uz pogas.

## Python kodā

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

`button.open()` nolaiž kalendāru no koda; tā atgriež `Calendar` vai `None`, ja rindā nevar ierakstīt datumu.

## Calendar

Kalendārs rāda mēnesi: augšējā rindā mēnesis un gads starp divām bultiņām, nedēļas dienu nosaukumi, sešas nedēļas un
zem tām diena zem kursora, uzrakstīta pēc `date_format` -- tas, ko ierakstīs izvēle. Nedēļas sākas pirmdienā
(`first_weekday` vai `CalendarView.default_first_weekday` visiem kalendāriem). Klikšķis uz mēneša vai gada nolaiž to
sarakstu. `CalendarView` ir tas pats režģis bez rāmja, atsevišķam logam.

| `CalendarView` īpašība | Noklusējums | Kas tā ir |
|---|---|---|
| `day` | `2000-01-01` | Diena zem kursora; rādītais mēnesis ir tās mēnesis. |
| `first_weekday` | `0` | Pirmās kolonnas nedēļas diena: 0 ir pirmdiena, 6 ir svētdiena. |
| `date_format` | `""` | Kā rinda zem nedēļām uzraksta dienu; ja tukšs, šādas rindas nav. |
| `system` | `"gregorian"` | Kalendārs, kurā ir režģis, atslēga no `navml.calendars.SYSTEMS`. |
| `label` | `""` | Kalendārs, kurā rinda zem nedēļām uzraksta dienu. |
| `compact` | `False` | Tikai tās nedēļas, kas mēnesī ir, ar uzrakstīto rindu tieši zem tām. |

## Īpašības

| Īpašība | Noklusējums | Kas tā ir |
|---|---|---|
| `link` | `None` | Rinda, ko poga nolasa un aizpilda. |
| `date_format` | `"%d-%m-%Y"` | Kā rinda raksta datumu, `strftime` direktīvās. |

## Taustiņi

Rindā:

| Taustiņš | Ko tas dara |
|---|---|
| Alt+Down | Nolaiž kalendāru |
| Up, Down | Maina datumu par vietu zem teksta kursora |

Kalendārā:

| Taustiņš | Ko tas dara |
|---|---|
| Left, Right, Up, Down | Diena, nedēļa |
| PgUp, PgDn | Mēnesis |
| Ctrl+PgUp, Ctrl+PgDn | Gads |
| Home, End | Mēneša pirmā un pēdējā diena |
| T | Šodiena |
| M, Y | Nolaiž mēnešu vai gadu sarakstu |
| Tab, Shift+Tab | Starp dienām, mēnesi un gadu |
| Enter, Space | Izvēlas dienu: tā nonāk rindā |
| Esc | Aizver, atstājot rindu tādu, kāda tā bija |

Klikšķis uz dienas to izvēlas; klikšķis uz bultiņas vai ritenītis pāršķir mēnesi.

## Skatīt arī

- [`DateButton` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md),
  [HistoryList](history-list.md)
- [Dialogi un vadīklas](../09-dialogs-and-controls.md)
