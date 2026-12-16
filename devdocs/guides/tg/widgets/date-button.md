<!-- source: 2d50aa797923 -->
# DateButton

Тугмаи `▐↓▌` дар паҳлӯи сатри сана ва `Calendar`-е, ки он ба поён мекушояд: `TCalendarView`-и Turbo Vision бо
курсоре, ки интихоб мекунад. Тугма сатри худро аз рӯи `date_format` мехонад, дар ҳамон рӯз (ё имрӯз) кушода мешавад
ва рӯзи интихобшударо бо ҳамон навишт ба сатр бармегардонад. [DateField](date-field.md) навиштаҷот, сатр ва ҳамин
тугма дар якҷоя аст.

![Сатри сана бо тақвими кушодаи он дар моҳи марти 2026](../../en/widgets/shots/date-button.svg)

## Дар нишонагузорӣ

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

`link` сатреро ном мебарад, ки тугма мехонад ва пур мекунад. Alt+Down дар сатр тақвимро ба поён мекушояд, ҳамон тавр
ки зер кардани тугма.

## Дар Python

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

`button.open()` тақвимро аз код ба поён мекушояд; он `Calendar`-ро бармегардонад ё `None`-ро, вақте ки сатр сана
гирифта наметавонад.

## Calendar

Тақвим як моҳро нишон медиҳад: дар сатри боло моҳ ва сол байни ду тир, номҳои рӯзҳои ҳафта, шаш ҳафта ва дар зери
онҳо рӯзи зери курсор, ки бо `date_format` навишта шудааст -- он чи интихоб ба сатр менависад. Ҳафтаҳо аз душанбе оғоз
мешаванд (`first_weekday` ё барои ҳамаи тақвимҳо `CalendarView.default_first_weekday`). Зер кардан дар моҳ ё сол
рӯйхати онҳоро ба поён мекушояд. `CalendarView` ҳамон шабака бе чаҳорчӯба аст, барои тирезаи алоҳида.

| Хосияти `CalendarView` | Пешфарз | Чист |
|---|---|---|
| `day` | `2000-01-01` | Рӯзи зери курсор; моҳи нишондодашуда моҳи ҳамин рӯз аст. |
| `first_weekday` | `0` | Рӯзи ҳафтаи сутуни аввал: 0 душанбе, 6 якшанбе. |
| `date_format` | `""` | Сатри зери ҳафтаҳо рӯзро чӣ тавр менависад; агар холӣ бошад, чунин сатр нест. |
| `system` | `"gregorian"` | Тақвиме, ки шабака дар он аст, калиде аз `navml.calendars.SYSTEMS`. |
| `label` | `""` | Тақвиме, ки сатри зери ҳафтаҳо рӯзро дар он менависад. |
| `compact` | `False` | Танҳо ҳафтаҳое, ки моҳ дорад, ва сатри навишташуда бевосита дар зери онҳо. |

## Хосиятҳо

| Хосият | Пешфарз | Чист |
|---|---|---|
| `link` | `None` | Сатре, ки тугма мехонад ва пур мекунад. |
| `date_format` | `"%d-%m-%Y"` | Сатр санаро чӣ тавр менависад, бо дастурҳои `strftime`. |

## Тугмаҳо

Дар сатр:

| Тугма | Чӣ мекунад |
|---|---|
| Alt+Down | Тақвимро ба поён мекушояд |
| Up, Down | Санаро аз рӯи ҷузъи зери курсори матн як қадам тағйир медиҳад |

Дар тақвим:

| Тугма | Чӣ мекунад |
|---|---|
| Left, Right, Up, Down | Як рӯз, як ҳафта |
| PgUp, PgDn | Як моҳ |
| Ctrl+PgUp, Ctrl+PgDn | Як сол |
| Home, End | Рӯзи аввал ва охири моҳ |
| T | Имрӯз |
| M, Y | Рӯйхати моҳҳо ё солҳоро ба поён мекушояд |
| Tab, Shift+Tab | Байни рӯзҳо, моҳ ва сол |
| Enter, Space | Рӯзро интихоб мекунад: он ба сатр мегузарад |
| Esc | Мепӯшад ва сатрро ҳамон тавр мегузорад |

Зер кардан дар рӯз онро интихоб мекунад; зер кардан дар тир ё чархаки муш моҳро иваз мекунад.

## Инчунин нигаред

- [`DateButton` дар маълумотномаи китобхона](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md),
  [HistoryList](history-list.md)
- [Равзанаҳои гуфтугӯ ва унсурҳои идоракунӣ](../09-dialogs-and-controls.md)
