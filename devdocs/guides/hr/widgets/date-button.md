<!-- source: 2d50aa797923 -->
# DateButton

`▐↓▌` pokraj retka s datumom i `Calendar` koji on spušta: Turbo Visionov `TCalendarView` s pokazivačem koji
odabire. Gumb čita svoj redak prema `date_format`, otvara se na tom danu (ili današnjem) i upisuje odabrani dan natrag
u istom zapisu. [DateField](date-field.md) je natpis, redak i ovaj gumb u jednom.

![Redak s datumom i spuštenim kalendarom, na ožujku 2026.](../../en/widgets/shots/date-button.svg)

## U označavanju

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

`link` imenuje redak koji gumb čita i ispunjava. Alt+Down u retku spušta kalendar, kao i klik na gumb.

## U Pythonu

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

`button.open()` spušta kalendar iz koda; vraća `Calendar`, ili `None` kad redak ne može primiti datum.

## Calendar

Kalendar prikazuje mjesec: mjesec i godinu između dviju strelica u gornjem retku, nazive dana u tjednu, šest tjedana i
ispod njih dan pod pokazivačem zapisan prema `date_format` -- ono što će odabir upisati. Tjedni počinju ponedjeljkom
(`first_weekday`, ili `CalendarView.default_first_weekday` za svaki kalendar). Klik na mjesec ili godinu spušta
njihov popis. `CalendarView` je ista mreža bez okvira, za vlastiti prozor.

| Svojstvo `CalendarView` | Zadano | Što je |
|---|---|---|
| `day` | `2000-01-01` | Dan pod pokazivačem; prikazani mjesec je njegov mjesec. |
| `first_weekday` | `0` | Dan u tjednu prvog stupca: 0 je ponedjeljak, 6 nedjelja. |
| `date_format` | `""` | Kako redak ispod tjedana zapisuje dan; ako je prazno, tog retka nema. |
| `system` | `"gregorian"` | Kalendar u kojem je mreža, ključ iz `navml.calendars.SYSTEMS`. |
| `label` | `""` | Kalendar u kojem redak ispod tjedana zapisuje dan. |
| `compact` | `False` | Samo tjedni koje mjesec ima, a zapisani redak odmah ispod njih. |

## Svojstva

| Svojstvo | Zadano | Što je |
|---|---|---|
| `link` | `None` | Redak koji gumb čita i ispunjava. |
| `date_format` | `"%d-%m-%Y"` | Kako redak zapisuje datum, direktivama funkcije `strftime`. |

## Tipke

U retku:

| Tipka | Što radi |
|---|---|
| Alt+Down | Spušta kalendar |
| Up, Down | Mijenja datum za mjesto pod pokazivačem teksta |

U kalendaru:

| Tipka | Što radi |
|---|---|
| Left, Right, Up, Down | Dan, tjedan |
| PgUp, PgDn | Mjesec |
| Ctrl+PgUp, Ctrl+PgDn | Godina |
| Home, End | Prvi i zadnji dan mjeseca |
| T | Danas |
| M, Y | Spušta popis mjeseci ili godina |
| Tab, Shift+Tab | Između dana, mjeseca i godine |
| Enter, Space | Odabire dan: on ide u redak |
| Esc | Zatvara, a redak ostaje kakav je bio |

Klik na dan odabire ga; klik na strelicu, ili kotačić miša, okreće mjesec.

## Vidi također

- [`DateButton` u referentnom priručniku knjižnice](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md),
  [HistoryList](history-list.md)
- [Dijaloški okviri i kontrole](../09-dialogs-and-controls.md)
