<!-- source: 2d50aa797923 -->
# DateButton

`▐↓▌` blakus datuma rindai i `Calendar`, kuru jei izmat: Turbo Vision `TCalendarView` ar kursoru, kurs izavielej. Poga nūlosa sovu rindu piec `date_format`, atsaver iz tuos dīnys (voi šudiņ) i īroksta izavielātū dīnu atpakaļ tymā pošā pīrakstā. [DateField](date-field.md) ir paraksts, rinda i itei poga vīnā.

![Datuma rinda ar izmestu kalendaru, 2026 goda marts](../../en/widgets/shots/date-button.svg)

## Īzeimēšonā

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

`link` nūsauc rindu, kuru poga nūlosa i aizpylda. Alt+Down rindā izmat kalendaru, taipat kai klikšķs iz pogys.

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

`button.open()` izmat kalendaru nu koda; jis atgrīž `Calendar`, voi `None`, kod rinda navar pajimt datumu.

## Kalendars

Kalendars ruoda mienesi: mienesi i godu storp divom bultom viersejā rindā, nedeļys dīnu nūsaukumus, sešys nedeļys i zam jūs dīnu zam kursora, pīraksteitu `date_format` formā -- tū, kū izviele īraksteis. Nedeļys suocās ar pyrmūdīni (`first_weekday`, voi `CalendarView.default_first_weekday` vysim kalendarim). Klikšķs iz mienesa voi goda izmat jūs sarokstu. `CalendarView` ir tys pats režgs bez ruoma, sovam lūgam.

| `CalendarView` eipašeiba | Nūklusiejums | Kas tys ir |
|---|---|---|
| `day` | `2000-01-01` | Dīna zam kursora; ruodeitais mienesis ir juos mienesis. |
| `first_weekday` | `0` | Pyrmuos kolonys nedeļys dīna: 0 ir pyrmūdīne, 6 ir svātdīne. |
| `date_format` | `""` | Kai rinda zam nedeļom pīroksta dīnu; tukšs -- taidys rindys nav. |
| `system` | `"gregorian"` | Kalendars, kurā ir režgs, atslāga nu `navml.calendars.SYSTEMS`. |
| `label` | `""` | Kalendars, kurā rinda zam nedeļom pīroksta dīnu. |
| `compact` | `False` | Viņ tuos nedeļys, kuruos ir mienesī, pīraksteituo rinda tīši zam jūs. |

## Eipašeibys

| Eipašeiba | Nūklusiejums | Kas tys ir |
|---|---|---|
| `link` | `None` | Rinda, kuru poga nūlosa i aizpylda. |
| `date_format` | `"%d-%m-%Y"` | Kai rinda pīroksta datumu, `strftime` direktivuos. |

## Tausteni

Rindā:

| Tausteņs | Kū dora |
|---|---|
| Alt+Down | Izmat kalendaru |
| Up, Down | Maina datumu par vīnu tymā daļā, kas ir zam teksta kursora |

Kalendarā:

| Tausteņs | Kū dora |
|---|---|
| Left, Right, Up, Down | Par dīnu, par nedeļu |
| PgUp, PgDn | Par mienesi |
| Ctrl+PgUp, Ctrl+PgDn | Par godu |
| Home, End | Mienesa pyrmuo i pādejuo dīna |
| T | Šudiņ |
| M, Y | Izmat mienešu voi godu sarokstu |
| Tab, Shift+Tab | Storp dīnom, mienesi i godu |
| Enter, Space | Izavieleit dīnu: jei īīt rindā |
| Esc | Aiztaiseit, atstuojūt rindu taidu, kaida jei beja |

Klikšķs iz dīnys jū izavielej; klikšķs iz bultys voi pelis ritenis puorsit mienesi.

## Verīs ari

- [`DateButton` bibliotekys rūkysgruomotā](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md), [HistoryList](history-list.md)
- [Dialogi i vadeiklys](../09-dialogs-and-controls.md)
