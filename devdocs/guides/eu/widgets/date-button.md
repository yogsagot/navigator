<!-- source: 2d50aa797923 -->
# DateButton

Data-lerro baten ondoko `▐↓▌` botoia, eta zabaltzen duen `Calendar`: Turbo Vision-en `TCalendarView`, aukeratzen duen kurtsore batekin. Botoiak bere lerroa `date_format` formatuaren arabera irakurtzen du, egun horretan irekitzen da (edo gaur), eta aukeratutako eguna idazkera berean idazten du lerroan. [DateField](date-field.md) bat etiketa bat, lerro bat eta botoi hau dira bakar batean.

![Data-lerro bat bere egutegia zabalduta, 2026ko martxoan](../../en/widgets/shots/date-button.svg)

## Markaketan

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

`link` propietateak botoiak irakurtzen eta betetzen duen lerroa izendatzen du. Lerroan Alt+Down sakatzeak egutegia zabaltzen du, botoiaren gaineko klik batek bezala.

## Pythonen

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

`button.open()` metodoak egutegia koditik zabaltzen du; `Calendar` itzultzen du, edo `None` lerroak data bat hartu ezin duenean.

## Egutegia

Egutegiak hilabete bat erakusten du: hilabetea eta urtea bi geziren artean goiko errenkadan, asteko egunen izenak, sei aste, eta haien azpian kurtsorearen azpiko eguna `date_format` formatuan idatzia -- aukeratzeak idatziko duena. Asteak astelehenean hasten dira (`first_weekday`, edo `CalendarView.default_first_weekday` egutegi guztietarako). Hilabetearen edo urtearen gaineko klik batek haien zerrenda bat zabaltzen du. `CalendarView` sareta bera da markorik gabe, bere leiho propio baterako.

| `CalendarView` propietatea | Lehenetsia | Zer den |
|---|---|---|
| `day` | `2000-01-01` | Kurtsorearen azpiko eguna; erakusten den hilabetea haren hilabetea da. |
| `first_weekday` | `0` | Lehen zutabeko asteko eguna: 0 astelehena da, 6 igandea. |
| `date_format` | `""` | Asteen azpiko errenkadak eguna nola idazten duen; hutsik, ez dago errenkada hori. |
| `system` | `"gregorian"` | Saretaren egutegia, `navml.calendars.SYSTEMS` hiztegiko gako bat. |
| `label` | `""` | Asteen azpiko errenkadak eguna zein egutegitan idazten duen. |
| `compact` | `False` | Hilabeteak dituen asteak bakarrik, idatzitako errenkada haien azpian bertan. |

## Propietateak

| Propietatea | Lehenetsia | Zer den |
|---|---|---|
| `link` | `None` | Botoiak irakurtzen eta betetzen duen lerroa. |
| `date_format` | `"%d-%m-%Y"` | Lerroak data bat nola idazten duen, `strftime` funtzioaren direktibetan. |

## Teklak

Lerroan:

| Tekla | Zer egiten duen |
|---|---|
| Alt+Down | Egutegia zabaldu |
| Up, Down | Data testu-kurtsorearen azpiko posizioaren arabera urratsez aldatu |

Egutegian:

| Tekla | Zer egiten duen |
|---|---|
| Left, Right, Up, Down | Egun bat, aste bat |
| PgUp, PgDn | Hilabete bat |
| Ctrl+PgUp, Ctrl+PgDn | Urte bat |
| Home, End | Hilabetearen lehen eta azken eguna |
| T | Gaur |
| M, Y | Hilabeteen edo urteen zerrenda zabaldu |
| Tab, Shift+Tab | Egunen, hilabetearen eta urtearen artean |
| Enter, Space | Eguna aukeratu: lerrora doa |
| Esc | Itxi, lerroa zegoen bezala utzita |

Egun baten gaineko klik batek hura aukeratzen du; gezi baten gaineko klik batek, edo sagu-gurpilak, hilabetea aldatzen du.

## Ikusi hauek ere

- [`DateButton` liburutegiaren erreferentzian](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md), [HistoryList](history-list.md)
- [Elkarrizketa-koadroak eta kontrolak](../09-dialogs-and-controls.md)
