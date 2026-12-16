<!-- source: 2d50aa797923 -->
# DateButton

Sene setiriniň ýanyndaky `▐↓▌` we onuň aşak açýan `Calendar`-y: saýlaýan kursorly Turbo Vision-yň `TCalendarView`-y.
Düwme öz setirini `date_format` boýunça okaýar, şol günde (ýa-da şu günde) açylýar we saýlanan güni şol ýazylyşda
yzyna ýazýar. [DateField](date-field.md) ýazgy, setir we bu düwme bir ýerde.

![Senenamasy aşak açylan sene setiri, 2026-njy ýylyň marty](../../en/widgets/shots/date-button.svg)

## Belgilemede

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

`link` düwmäniň okaýan we doldurýan setirini atlandyrýar. Setirde Alt+Down düwmä basyş ýaly senenamany aşak açýar.

## Python-da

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

`button.open()` senenamany koddan açýar; ol `Calendar`-y ýa-da setir sene alyp bilmeýän bolsa `None` gaýtarýar.

## Calendar

Senenama bir aýy görkezýär: ýokarky hatarda iki okuň arasynda aý we ýyl, hepdäniň günleriniň atlary, alty hepde,
olaryň aşagynda bolsa kursoryň astyndaky gün `date_format`-da ýazylan görnüşde -- saýlamagyň ýazjak zady. Hepdeler
duşenbeden başlaýar (`first_weekday` ýa-da ähli senenamalar üçin `CalendarView.default_first_weekday`). Aýa ýa-da
ýyla basmak olaryň sanawyny açýar. `CalendarView` çarçuwasyz şol bir gözenek, öz aýratyn penjiresi üçin.

| `CalendarView` häsiýeti | Adaty baha | Näme |
|---|---|---|
| `day` | `2000-01-01` | Kursoryň astyndaky gün; görkezilýän aý onuň aýydyr. |
| `first_weekday` | `0` | Birinji sütüniň hepde güni: 0 duşenbe, 6 ýekşenbe. |
| `date_format` | `""` | Hepdeleriň aşagyndaky hataryň güni nähili ýazýandygy; boş bolsa, beýle hatar ýok. |
| `system` | `"gregorian"` | Gözenegiň senenamasy, `navml.calendars.SYSTEMS`-iň açary. |
| `label` | `""` | Hepdeleriň aşagyndaky hataryň güni ýazýan senenamasy. |
| `compact` | `False` | Diňe aýyň öz hepdeleri, ýazylan hatar göni olaryň aşagynda. |

## Häsiýetler

| Häsiýet | Adaty baha | Näme |
|---|---|---|
| `link` | `None` | Düwmäniň okaýan we doldurýan setiri. |
| `date_format` | `"%d-%m-%Y"` | Setiriň senäni nähili ýazýandygy, `strftime`-yň direktiwalarynda. |

## Düwmeler

Setirde:

| Düwme | Näme edýär |
|---|---|
| Alt+Down | Senenamany aşak açýar |
| Up, Down | Senäni karetkanyň astyndaky orun boýunça bir ädim üýtgedýär |

Senenamada:

| Düwme | Näme edýär |
|---|---|
| Left, Right, Up, Down | Bir gün, bir hepde |
| PgUp, PgDn | Bir aý |
| Ctrl+PgUp, Ctrl+PgDn | Bir ýyl |
| Home, End | Aýyň birinji we soňky güni |
| T | Şu gün |
| M, Y | Aýlaryň ýa-da ýyllaryň sanawyny açýar |
| Tab, Shift+Tab | Günleriň, aýyň we ýylyň arasynda |
| Enter, Space | Güni saýlaýar: ol setire düşýär |
| Esc | Setiri öňki ýagdaýynda goýup ýapýar |

Güne basmak ony saýlaýar; oka basmak ýa-da syçanyň tigirjigi aýy çalyşýar.

## Şeýle hem serediň

- [`DateButton` kitaphana salgylanmasynda](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md),
  [HistoryList](history-list.md)
- [Dialog penjireleri we dolandyryş elementleri](../09-dialogs-and-controls.md)
