<!-- source: 2d50aa797923 -->
# DateButton

Päivämäärärivin vieressä oleva `▐↓▌` ja `Calendar`, jonka se avaa alas: Turbo Visionin `TCalendarView`, jonka
kohdistin valitsee. Painike lukee rivinsä muodon `date_format` mukaan, avautuu sille päivälle (tai tälle päivälle) ja
kirjoittaa valitun päivän takaisin samassa kirjoitusasussa. [DateField](date-field.md) on teksti, rivi ja tämä
painike yhdessä.

![Päivämäärärivi, jonka kalenteri on avattu alas maaliskuuhun 2026](../../en/widgets/shots/date-button.svg)

## Merkintäkielellä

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

`link` nimeää rivin, jonka painike lukee ja täyttää. Alt+Down rivillä avaa kalenterin alas, kuten painikkeen
napsautuskin.

## Pythonilla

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

`button.open()` avaa kalenterin alas koodista; se palauttaa `Calendar`-olion, tai `None`, kun rivi ei voi ottaa
päivämäärää.

## Kalenteri

Kalenteri näyttää kuukauden: kuukauden ja vuoden kahden nuolen välissä ylimmällä rivillä, viikonpäivien nimet, kuusi
viikkoa ja niiden alla kohdistimen alla olevan päivän muodossa `date_format` -- sen, minkä valitseminen kirjoittaa.
Viikot alkavat maanantaista (`first_weekday`, tai `CalendarView.default_first_weekday` kaikille kalentereille).
Napsautus kuukauteen tai vuoteen avaa niiden luettelon alas. `CalendarView` on sama ruudukko ilman kehystä, omaa
ikkunaa varten.

| `CalendarView`-ominaisuus | Oletus | Mikä se on |
|---|---|---|
| `day` | `2000-01-01` | Kohdistimen alla oleva päivä; näytetty kuukausi on sen kuukausi. |
| `first_weekday` | `0` | Ensimmäisen sarakkeen viikonpäivä: 0 on maanantai, 6 sunnuntai. |
| `date_format` | `""` | Miten viikkojen alla oleva rivi kirjoittaa päivän; tyhjänä riviä ei ole. |
| `system` | `"gregorian"` | Kalenteri, jonka mukainen ruudukko on, avain luettelossa `navml.calendars.SYSTEMS`. |
| `label` | `""` | Kalenteri, jonka mukaan viikkojen alla oleva rivi kirjoittaa päivän. |
| `compact` | `False` | Vain kuukauden omat viikot, kirjoitettu rivi heti niiden alla. |

## Ominaisuudet

| Ominaisuus | Oletus | Mikä se on |
|---|---|---|
| `link` | `None` | Rivi, jonka painike lukee ja täyttää. |
| `date_format` | `"%d-%m-%Y"` | Miten rivi kirjoittaa päivämäärän, `strftime`-funktion muotoilukoodeilla. |

## Näppäimet

Rivillä:

| Näppäin | Mitä se tekee |
|---|---|
| Alt+Down | Avaa kalenterin alas |
| Up, Down | Muuttaa päivämäärää tekstikohdistimen alla olevan kohdan verran |

Kalenterissa:

| Näppäin | Mitä se tekee |
|---|---|
| Left, Right, Up, Down | Päivä, viikko |
| PgUp, PgDn | Kuukausi |
| Ctrl+PgUp, Ctrl+PgDn | Vuosi |
| Home, End | Kuukauden ensimmäinen ja viimeinen päivä |
| T | Tämä päivä |
| M, Y | Avaa kuukausien tai vuosien luettelon alas |
| Tab, Shift+Tab | Päivien, kuukauden ja vuoden välillä |
| Enter, Space | Valitsee päivän: se menee riville |
| Esc | Sulkee ja jättää rivin ennalleen |

Napsautus päivään valitsee sen; napsautus nuoleen tai hiiren rulla vaihtaa kuukautta.

## Katso myös

- [`DateButton` kirjastoviitteessä](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md),
  [HistoryList](history-list.md)
- [Valintaikkunat ja ohjausobjektit](../09-dialogs-and-controls.md)
