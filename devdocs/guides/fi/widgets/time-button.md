<!-- source: 5f9aca1879be -->
# TimeButton

Kellonaikarivin vieressä oleva `▐↓▌` ja `TimePicker`, jonka se avaa alas: pieni kellotaulu, jossa tunnit, minuutit ja
sekunnit ovat rinnakkain ja kunkin ylä- ja alapuolella nuoli. Painike lukee rivinsä muodon `time_format` mukaan,
avautuu sille kellonajalle (tai nykyhetkeen) ja kirjoittaa valitun kellonajan takaisin samassa kirjoitusasussa.
[TimeField](time-field.md) on teksti, rivi ja tämä painike yhdessä.

![Kellonaikarivi, jonka valitsin on avattu alas aikaan 09:30:00](../../en/widgets/shots/time-button.svg)

## Merkintäkielellä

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

`link` nimeää rivin, jonka painike lukee ja täyttää. Alt+Down rivillä avaa valitsimen alas, kuten painikkeen
napsautuskin.

## Pythonilla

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

`button.open()` avaa valitsimen alas koodista; se palauttaa `TimePicker`-olion, tai `None`, kun rivi ei voi ottaa
kellonaikaa.

## TimePicker

| `TimePicker`-ominaisuus | Oletus | Mikä se on |
|---|---|---|
| `values` | `(0, 0, 0)` | Tunnit, minuutit ja sekunnit, aina 24 tunnin muodossa. |
| `column` | `0` | Minkä niistä näppäimet muuttavat: 0, 1 tai 2. |
| `seconds` | `True` | Näytetäänkö ja muutetaanko sekunnit. |
| `twelve` | `False` | Näytetäänkö tunti välillä 1–12, viimeisenä `am`/`pm`-sarake. |

Painike asettaa `seconds`- ja `twelve`-ominaisuudet muotonsa mukaan: `%S` näyttää sekunnit, `%p` `am`/`pm`-sarakkeen.

## Ominaisuudet

| Ominaisuus | Oletus | Mikä se on |
|---|---|---|
| `link` | `None` | Rivi, jonka painike lukee ja täyttää. |
| `time_format` | `"%H:%M:%S"` | Miten rivi kirjoittaa kellonajan, `strftime`-funktion muotoilukoodeilla. |

## Näppäimet

Rivillä:

| Näppäin | Mitä se tekee |
|---|---|
| Alt+Down | Avaa valitsimen alas |
| Up, Down | Muuttaa kellonaikaa tekstikohdistimen alla olevan kohdan verran |

Valitsimessa:

| Näppäin | Mitä se tekee |
|---|---|
| Left, Right, Tab, Shift+Tab | Valitsee tunnit, minuutit tai sekunnit |
| Up, Down | Muuttaa valittua yhdellä, reunalta alkuun |
| PgUp, PgDn | Muuttaa sitä kymmenellä |
| kaksi numeroa | Asettaa sen ja siirtyy seuraavaan |
| N | Nyt |
| A, P | Aamupäivä tai iltapäivä, 12 tunnin kellotaululla |
| Enter | Valitsee: kellonaika menee riville |
| Esc | Sulkee ja jättää rivin ennalleen |

Napsautus lukuun valitsee sen, napsautus kohtaan `▲` tai `▼` muuttaa sitä, ja hiiren rulla luvun päällä muuttaa sitä
lukua.

## Katso myös

- [`TimeButton` kirjastoviitteessä](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [Valintaikkunat ja ohjausobjektit](../09-dialogs-and-controls.md)
