<!-- source: 5f9aca1879be -->
# TimeButton

Ang `▐↓▌` sa tabi ng isang linya ng oras, at ang `TimePicker` na ibinababa nito: isang maliit na mukha ng orasan na magkakatabi ang mga oras, minuto at segundo at may arrow sa itaas at sa ilalim ng bawat isa. Binabasa ng button ang linya nito ayon sa `time_format`, bumubukas sa oras na iyon (o ngayon), at isinusulat pabalik ang napiling oras sa parehong pagbaybay. Ang [TimeField](time-field.md) ay caption, linya at ang button na ito sa iisa.

![Isang linya ng oras na nakababa ang picker nito sa 09:30:00](../../en/widgets/shots/time-button.svg)

## Sa markup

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

Pinangangalanan ng `link` ang linyang binabasa at pinupunan ng button. Ibinababa ng Alt+Down sa linya ang picker, gaya ng ginagawa ng click sa button.

## Sa Python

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

Ibinababa ng `button.open()` ang picker mula sa code; isinasagot nito ang `TimePicker`, o `None` kapag hindi makatanggap ng oras ang linya.

## Ang TimePicker

| Property ng `TimePicker` | Default | Ano ito |
|---|---|---|
| `values` | `(0, 0, 0)` | Ang mga oras, minuto at segundo, laging 24 na oras. |
| `column` | `0` | Alin sa mga ito ang binabago ng mga key: 0, 1 o 2. |
| `seconds` | `True` | Kung ipinapakita at binabago ang mga segundo. |
| `twelve` | `False` | Kung ipinapakita ang oras mula 1 hanggang 12, na may column na `am`/`pm` sa huli. |

Itinatakda ng button ang `seconds` at `twelve` mula sa format nito: ipinapakita ng `%S` ang mga segundo, ng `%p` ang column na `am`/`pm`.

## Mga property

| Property | Default | Ano ito |
|---|---|---|
| `link` | `None` | Ang linyang binabasa at pinupunan ng button. |
| `time_format` | `"%H:%M:%S"` | Kung paano binabaybay ng linya ang oras, sa mga directive ng `strftime`. |

## Mga key

Sa linya:

| Key | Ginagawa nito |
|---|---|
| Alt+Down | Ibaba ang picker |
| Up, Down | Baguhin ang oras ng isa sa bahaging nasa ilalim ng caret |

Sa picker:

| Key | Ginagawa nito |
|---|---|
| Left, Right, Tab, Shift+Tab | Piliin ang mga oras, minuto o segundo |
| Up, Down | Baguhin ng isa ang napili, umiikot pabalik |
| PgUp, PgDn | Baguhin ito ng sampu |
| dalawang digit | Itakda ito, at magpatuloy sa susunod |
| N | Ngayon |
| A, P | Umaga o hapon, sa mukhang 12 oras |
| Enter | Pumili: napupunta ang oras sa linya |
| Esc | Isara, iniiwan ang linya gaya ng dati |

Pinipili ng click sa isang numero ang numerong iyon, binabago ito ng click sa `▲` o `▼`, at binabago ng wheel ng mouse sa ibabaw ng isang numero ang numerong iyon.

## Tingnan din

- [`TimeButton` sa sanggunian ng library](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [Mga dialog at control](../09-dialogs-and-controls.md)
