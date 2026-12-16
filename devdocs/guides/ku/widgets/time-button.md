<!-- source: 5f9aca1879be -->
# TimeButton

`▐↓▌`-a li kêleka rêzeke demê, û `TimePicker`-a ku ew dadixe: rûyekî saetê yê biçûk bi saet, deqîqe û saniyeyan kêlek
bi kêlek û tîrek li jor û jêrê her yekê. Bişkojk rêza xwe li gorî `time_format` dixwîne, li ser wê demê (an niha)
vedibe, û dema hilbijartî bi heman nivîsandinê dinivîse rêzê. [TimeField](time-field.md) sernavek, rêzek û ev bişkojk
e di yekê de.

![Rêzeke demê bi hilbijêra wê ya daketî li ser 09:30:00](../../en/widgets/shots/time-button.svg)

## Di nîşankirinê de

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

`link` navê wê rêzê dide ku bişkojk dixwîne û tije dike. Alt+Down di rêzê de hilbijêrê dadixe, wek tikandina li ser
bişkojkê.

## Di Python-ê de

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

`button.open()` hilbijêrê ji kodê dadixe; ew `TimePicker`-ê vedigerîne, an `None` gava rêz nikare demekê bigire.

## TimePicker

| Taybetmendiya `TimePicker` | Pêşdanasîn | Çi ye |
|---|---|---|
| `values` | `(0, 0, 0)` | Saet, deqîqe û saniye, her tim 24-saetî. |
| `column` | `0` | Bişkojk kîjanê ji wan diguherînin: 0, 1 an 2. |
| `seconds` | `True` | Gelo saniye tên nîşandan û guherandin. |
| `twelve` | `False` | Gelo saet ji 1 heta 12 tê nîşandan, bi stûneke `am`/`pm` li dawiyê. |

Bişkojk `seconds` û `twelve` ji formata xwe datîne: `%S` saniyeyan nîşan dide, `%p` stûna `am`/`pm`.

## Taybetmendî

| Taybetmendî | Pêşdanasîn | Çi ye |
|---|---|---|
| `link` | `None` | Rêza ku bişkojk dixwîne û tije dike. |
| `time_format` | `"%H:%M:%S"` | Rêz demekê çawa dinivîse, bi direktîfên `strftime`-ê. |

## Bişkojk

Di rêzê de:

| Bişkojk | Çi dike |
|---|---|
| Alt+Down | Hilbijêrê dadixe |
| Up, Down | Demê bi wê beşê ku di bin caret-ê de ye gavekê diguherîne |

Di hilbijêrê de:

| Bişkojk | Çi dike |
|---|---|
| Left, Right, Tab, Shift+Tab | Saet, deqîqe an saniyeyan hildibijêre |
| Up, Down | Ya hilbijartî yek bi yek diguherîne, li dawiyê vedigere serî |
| PgUp, PgDn | Wê bi dehan diguherîne |
| du reqem | Wê datîne, û derbasî ya din dibe |
| N | Niha |
| A, P | Berî nîvro an piştî nîvro, li ser rûyekî 12-saetî |
| Enter | Hildibijêre: dem dikeve rêzê |
| Esc | Digire, rêzê wek ku bû dihêle |

Tikandina li ser hejmarekê wê hildibijêre, tikandina li ser `▲` an `▼` wê diguherîne, û gera mişkê li ser hejmarekê wê
diguherîne.

## Binêre jî

- [`TimeButton` di referansa pirtûkxaneyê de](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [Diyalog û kontrol](../09-dialogs-and-controls.md)
