<!-- source: 2d50aa797923 -->
# DateButton

`▐↓▌` kuupäevarea kõrval ja `Calendar`, mille see avab: Turbo Visioni `TCalendarView` kursoriga, mis valib. Nupp
loeb oma rida vormingu `date_format` järgi, avaneb sellel päeval (või tänasel) ja kirjutab valitud päeva tagasi samas
kirjapildis. [DateField](date-field.md) on pealdis, rida ja see nupp ühes.

![Kuupäevarida avatud kalendriga, märts 2026](../../en/widgets/shots/date-button.svg)

## Märgistuses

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

`link` nimetab rea, mida nupp loeb ja täidab. Alt+Down reas avab kalendri, nagu ka klõps nupul.

## Pythonis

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

`button.open()` avab kalendri koodist; see tagastab `Calendar`-i või `None`, kui rida ei saa kuupäeva võtta.

## Calendar

Kalender näitab kuud: kuu ja aasta kahe noole vahel ülemisel real, nädalapäevade nimed, kuus nädalat ja nende all
kursori all olev päev vormingus `date_format` -- see, mille valimine kirjutab. Nädalad algavad esmaspäevast
(`first_weekday` või iga kalendri jaoks `CalendarView.default_first_weekday`). Klõps kuul või aastal avab nende loendi.
`CalendarView` on sama ruudustik ilma raamita, omaette akna jaoks.

| `CalendarView` omadus | Vaikimisi | Mis see on |
|---|---|---|
| `day` | `2000-01-01` | Kursori all olev päev; näidatav kuu on selle kuu. |
| `first_weekday` | `0` | Esimese veeru nädalapäev: 0 on esmaspäev, 6 pühapäev. |
| `date_format` | `""` | Kuidas nädalate all olev rida päeva kirjutab; tühja korral sellist rida pole. |
| `system` | `"gregorian"` | Kalender, milles ruudustik on, võti sõnastikus `navml.calendars.SYSTEMS`. |
| `label` | `""` | Kalender, milles nädalate all olev rida päeva kirjutab. |
| `compact` | `False` | Ainult kuu nädalad, kirjutatud rida otse nende all. |

## Omadused

| Omadus | Vaikimisi | Mis see on |
|---|---|---|
| `link` | `None` | Rida, mida nupp loeb ja täidab. |
| `date_format` | `"%d-%m-%Y"` | Kuidas rida kuupäeva kirjutab, funktsiooni `strftime` direktiivides. |

## Klahvid

Reas:

| Klahv | Mida see teeb |
|---|---|
| Alt+Down | Avab kalendri |
| Up, Down | Muudab kuupäeva tekstikursori all oleva koha võrra |

Kalendris:

| Klahv | Mida see teeb |
|---|---|
| Left, Right, Up, Down | Päev, nädal |
| PgUp, PgDn | Kuu |
| Ctrl+PgUp, Ctrl+PgDn | Aasta |
| Home, End | Kuu esimene ja viimane päev |
| T | Täna |
| M, Y | Avab kuude või aastate loendi |
| Tab, Shift+Tab | Päevade, kuu ja aasta vahel |
| Enter, Space | Valib päeva: see läheb reale |
| Esc | Sulgeb, jättes rea selliseks, nagu see oli |

Klõps päeval valib selle; klõps noolel või hiireratas keerab kuud.

## Vaata ka

- [`DateButton` teegi teatmikus](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md),
  [HistoryList](history-list.md)
- [Dialoogiaknad ja juhtelemendid](../09-dialogs-and-controls.md)
