<!-- source: 2d50aa797923 -->
# DateButton

`▐↓▌`-a li kêleka rêzeke dîrokê, û `Calendar`-a ku ew dadixe: `TCalendarView`-a Turbo Vision-ê bi nîşankerekê ku
hildibijêre. Bişkojk rêza xwe li gorî `date_format` dixwîne, li ser wê rojê (an îro) vedibe, û roja hilbijartî bi heman
nivîsandinê dinivîse rêzê. [DateField](date-field.md) sernavek, rêzek û ev bişkojk e di yekê de.

![Rêzeke dîrokê bi salnameya wê ya daketî, li ser March 2026](../../en/widgets/shots/date-button.svg)

## Di nîşankirinê de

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

`link` navê wê rêzê dide ku bişkojk dixwîne û tije dike. Alt+Down di rêzê de salnameyê dadixe, wek tikandina li ser
bişkojkê.

## Di Python-ê de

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

`button.open()` salnameyê ji kodê dadixe; ew `Calendar`-ê vedigerîne, an `None` gava rêz nikare dîrokekê bigire.

## Calendar

Salname mehekê nîşan dide: meh û sal di navbera du tîran de li rêza jorîn, navên rojên hefteyê, şeş hefte, û di bin
wan de roja di bin nîşankerê de bi `date_format` nivîsandî -- ya ku hilbijartin dê binivîse. Hefte bi Duşemê dest pê
dikin (`first_weekday`, an `CalendarView.default_first_weekday` ji bo her salnameyê). Tikandina li ser mehê an salê
lîsteyeke wan dadixe. `CalendarView` heman tor e bê çarçove, ji bo paceyeke wê ya xwe.

| Taybetmendiya `CalendarView` | Pêşdanasîn | Çi ye |
|---|---|---|
| `day` | `2000-01-01` | Roja di bin nîşankerê de; meha ku tê nîşandan meha wê ye. |
| `first_weekday` | `0` | Roja hefteyê ya stûna yekem: 0 Duşem e, 6 Yekşem e. |
| `date_format` | `""` | Rêza di bin hefteyan de rojê çawa dinivîse; vala be, rêzeke wisa tune. |
| `system` | `"gregorian"` | Salnameya ku tor pê ye, mifteyeke `navml.calendars.SYSTEMS`. |
| `label` | `""` | Salnameya ku rêza di bin hefteyan de rojê pê dinivîse. |
| `compact` | `False` | Tenê hefteyên ku meh hene, rêza nivîsandî rasterast di bin wan de. |

## Taybetmendî

| Taybetmendî | Pêşdanasîn | Çi ye |
|---|---|---|
| `link` | `None` | Rêza ku bişkojk dixwîne û tije dike. |
| `date_format` | `"%d-%m-%Y"` | Rêz dîrokekê çawa dinivîse, bi direktîfên `strftime`-ê. |

## Bişkojk

Di rêzê de:

| Bişkojk | Çi dike |
|---|---|
| Alt+Down | Salnameyê dadixe |
| Up, Down | Dîrokê bi wê beşê ku di bin caret-ê de ye gavekê diguherîne |

Di salnameyê de:

| Bişkojk | Çi dike |
|---|---|
| Left, Right, Up, Down | Rojek, hefteyek |
| PgUp, PgDn | Mehek |
| Ctrl+PgUp, Ctrl+PgDn | Salek |
| Home, End | Roja yekem û ya dawî ya mehê |
| T | Îro |
| M, Y | Lîsteya mehan an salan dadixe |
| Tab, Shift+Tab | Di navbera rojan, mehê û salê de |
| Enter, Space | Rojê hildibijêre: ew dikeve rêzê |
| Esc | Digire, rêzê wek ku bû dihêle |

Tikandina li ser rojekê wê hildibijêre; tikandina li ser tîrekê, an gera mişkê, mehê diguherîne.

## Binêre jî

- [`DateButton` di referansa pirtûkxaneyê de](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md),
  [HistoryList](history-list.md)
- [Diyalog û kontrol](../09-dialogs-and-controls.md)
