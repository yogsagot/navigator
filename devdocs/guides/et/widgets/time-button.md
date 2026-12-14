<!-- source: 5f9aca1879be -->
# TimeButton

`▐↓▌` kellaajarea kõrval ja `TimePicker`, mille see avab: väike kellasihverplaat, kus tunnid, minutid ja sekundid on
kõrvuti ning igaühe kohal ja all on nool. Nupp loeb oma rida vormingu `time_format` järgi, avaneb sellel kellaajal
(või praegusel) ja kirjutab valitud kellaaja tagasi samas kirjapildis. [TimeField](time-field.md) on pealdis, rida ja
see nupp ühes.

![Kellaajarida avatud kellaajavalijaga, 09:30:00](../../en/widgets/shots/time-button.svg)

## Märgistuses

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

`link` nimetab rea, mida nupp loeb ja täidab. Alt+Down reas avab kellaajavalija, nagu ka klõps nupul.

## Pythonis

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

`button.open()` avab kellaajavalija koodist; see tagastab `TimePicker`-i või `None`, kui rida ei saa kellaaega võtta.

## TimePicker

| `TimePicker` omadus | Vaikimisi | Mis see on |
|---|---|---|
| `values` | `(0, 0, 0)` | Tunnid, minutid ja sekundid, alati 24-tunnise kella järgi. |
| `column` | `0` | Millist neist klahvid muudavad: 0, 1 või 2. |
| `seconds` | `True` | Kas sekundeid näidatakse ja muudetakse. |
| `twelve` | `False` | Kas tundi näidatakse 1-st 12-ni, viimaseks veeruks `am`/`pm`. |

Nupp määrab `seconds` ja `twelve` oma vormingu järgi: `%S` näitab sekundeid, `%p` veergu `am`/`pm`.

## Omadused

| Omadus | Vaikimisi | Mis see on |
|---|---|---|
| `link` | `None` | Rida, mida nupp loeb ja täidab. |
| `time_format` | `"%H:%M:%S"` | Kuidas rida kellaaega kirjutab, funktsiooni `strftime` direktiivides. |

## Klahvid

Reas:

| Klahv | Mida see teeb |
|---|---|
| Alt+Down | Avab kellaajavalija |
| Up, Down | Muudab kellaaega tekstikursori all oleva koha võrra |

Kellaajavalijas:

| Klahv | Mida see teeb |
|---|---|
| Left, Right, Tab, Shift+Tab | Valib tunnid, minutid või sekundid |
| Up, Down | Muudab valitut ühe võrra, ringiga ümber |
| PgUp, PgDn | Muudab seda kümne võrra |
| kaks numbrit | Määrab selle ja läheb edasi järgmisele |
| N | Praegu |
| A, P | Enne või pärast keskpäeva, 12-tunnisel sihverplaadil |
| Enter | Valib: kellaaeg läheb reale |
| Esc | Sulgeb, jättes rea selliseks, nagu see oli |

Klõps arvul valib selle, klõps märgil `▲` või `▼` muudab seda, ja hiireratas arvu kohal muudab just seda arvu.

## Vaata ka

- [`TimeButton` teegi teatmikus](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [Dialoogiaknad ja juhtelemendid](../09-dialogs-and-controls.md)
