<!-- source: 5f9aca1879be -->
# TimeButton

Ordu-lerro baten ondoko `▐↓▌` botoia, eta zabaltzen duen `TimePicker`: erlojuaren aurpegi txiki bat, orduak, minutuak eta segundoak elkarren ondoan dituena eta bakoitzaren gainean eta azpian gezi bat. Botoiak bere lerroa `time_format` formatuaren arabera irakurtzen du, ordu horretan irekitzen da (edo oraingoan), eta aukeratutako ordua idazkera berean idazten du lerroan. [TimeField](time-field.md) bat etiketa bat, lerro bat eta botoi hau dira bakar batean.

![Ordu-lerro bat bere hautatzailea 09:30:00 orduan zabalduta](../../en/widgets/shots/time-button.svg)

## Markaketan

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

`link` propietateak botoiak irakurtzen eta betetzen duen lerroa izendatzen du. Lerroan Alt+Down sakatzeak hautatzailea zabaltzen du, botoiaren gaineko klik batek bezala.

## Pythonen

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

`button.open()` metodoak hautatzailea koditik zabaltzen du; `TimePicker` itzultzen du, edo `None` lerroak ordu bat hartu ezin duenean.

## TimePicker

| `TimePicker` propietatea | Lehenetsia | Zer den |
|---|---|---|
| `values` | `(0, 0, 0)` | Orduak, minutuak eta segundoak, beti 24 orduko formatuan. |
| `column` | `0` | Haietako zein aldatzen duten teklek: 0, 1 edo 2. |
| `seconds` | `True` | Segundoak erakusten eta aldatzen diren ala ez. |
| `twelve` | `False` | Ordua 1etik 12ra erakusten den ala ez, `am`/`pm` zutabe bat azkenean duela. |

Botoiak bere formatutik ezartzen ditu `seconds` eta `twelve`: `%S` direktibak segundoak erakusten ditu, `%p` direktibak `am`/`pm` zutabea.

## Propietateak

| Propietatea | Lehenetsia | Zer den |
|---|---|---|
| `link` | `None` | Botoiak irakurtzen eta betetzen duen lerroa. |
| `time_format` | `"%H:%M:%S"` | Lerroak ordu bat nola idazten duen, `strftime` funtzioaren direktibetan. |

## Teklak

Lerroan:

| Tekla | Zer egiten duen |
|---|---|
| Alt+Down | Hautatzailea zabaldu |
| Up, Down | Ordua testu-kurtsorearen azpiko posizioaren arabera urratsez aldatu |

Hautatzailean:

| Tekla | Zer egiten duen |
|---|---|
| Left, Right, Tab, Shift+Tab | Orduak, minutuak edo segundoak hautatu |
| Up, Down | Hautatutakoa bat aldatu, bueltaka |
| PgUp, PgDn | Hamar aldatu |
| bi digitu | Ezarri, eta hurrengora pasatu |
| N | Orain |
| A, P | Goiza edo arratsaldea, 12 orduko aurpegian |
| Enter | Aukeratu: ordua lerrora doa |
| Esc | Itxi, lerroa zegoen bezala utzita |

Zenbaki baten gaineko klik batek hura hautatzen du, `▲` edo `▼` gaineko klik batek aldatzen du, eta zenbaki baten gaineko sagu-gurpilak hura aldatzen du.

## Ikusi hauek ere

- [`TimeButton` liburutegiaren erreferentzian](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [Elkarrizketa-koadroak eta kontrolak](../09-dialogs-and-controls.md)
