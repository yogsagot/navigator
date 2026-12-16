<!-- source: 5f9aca1879be -->
# TimeButton

Тугмаи `▐↓▌` дар паҳлӯи сатри вақт ва `TimePicker`-е, ки он ба поён мекушояд: рӯи хурди соат, ки дар он соатҳо,
дақиқаҳо ва сонияҳо дар паҳлӯи ҳам ҷойгиранд ва болою поёни ҳар кадом тир ҳаст. Тугма сатри худро аз рӯи
`time_format` мехонад, дар ҳамон вақт (ё ҳозира) кушода мешавад ва вақти интихобшударо бо ҳамон навишт ба сатр
бармегардонад. [TimeField](time-field.md) навиштаҷот, сатр ва ҳамин тугма дар якҷоя аст.

![Сатри вақт бо интихобкунандаи кушодаи он дар 09:30:00](../../en/widgets/shots/time-button.svg)

## Дар нишонагузорӣ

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

`link` сатреро ном мебарад, ки тугма мехонад ва пур мекунад. Alt+Down дар сатр интихобкунандаро ба поён мекушояд,
ҳамон тавр ки зер кардани тугма.

## Дар Python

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

`button.open()` интихобкунандаро аз код ба поён мекушояд; он `TimePicker`-ро бармегардонад ё `None`-ро, вақте ки сатр
вақт гирифта наметавонад.

## TimePicker

| Хосияти `TimePicker` | Пешфарз | Чист |
|---|---|---|
| `values` | `(0, 0, 0)` | Соатҳо, дақиқаҳо ва сонияҳо, ҳамеша дар формати 24-соата. |
| `column` | `0` | Тугмаҳо кадоми онҳоро тағйир медиҳанд: 0, 1 ё 2. |
| `seconds` | `True` | Оё сонияҳо нишон дода ва тағйир дода мешаванд. |
| `twelve` | `False` | Оё соат аз 1 то 12 нишон дода мешавад, бо сутуни `am`/`pm` дар охир. |

Тугма `seconds` ва `twelve`-ро аз формати худ муқаррар мекунад: `%S` сонияҳоро нишон медиҳад, `%p` сутуни `am`/`pm`-ро.

## Хосиятҳо

| Хосият | Пешфарз | Чист |
|---|---|---|
| `link` | `None` | Сатре, ки тугма мехонад ва пур мекунад. |
| `time_format` | `"%H:%M:%S"` | Сатр вақтро чӣ тавр менависад, бо дастурҳои `strftime`. |

## Тугмаҳо

Дар сатр:

| Тугма | Чӣ мекунад |
|---|---|
| Alt+Down | Интихобкунандаро ба поён мекушояд |
| Up, Down | Вақтро аз рӯи ҷузъи зери курсори матн як қадам тағйир медиҳад |

Дар интихобкунанда:

| Тугма | Чӣ мекунад |
|---|---|
| Left, Right, Tab, Shift+Tab | Соатҳо, дақиқаҳо ё сонияҳоро интихоб мекунад |
| Up, Down | Ҷузъи интихобшударо як воҳид тағйир медиҳад, бо гузариш аз охир ба аввал |
| PgUp, PgDn | Онро даҳ воҳид тағйир медиҳад |
| ду рақам | Онро муқаррар мекунад ва ба ҷузъи навбатӣ мегузарад |
| N | Ҳозира |
| A, P | Пеш аз нисфирӯзӣ ё пас аз нисфирӯзӣ, дар рӯи 12-соата |
| Enter | Интихоб мекунад: вақт ба сатр мегузарад |
| Esc | Мепӯшад ва сатрро ҳамон тавр мегузорад |

Зер кардан дар рақам онро интихоб мекунад, зер кардан дар `▲` ё `▼` онро тағйир медиҳад, ва чархаки муш болои рақам
ҳамон рақамро тағйир медиҳад.

## Инчунин нигаред

- [`TimeButton` дар маълумотномаи китобхона](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [Равзанаҳои гуфтугӯ ва унсурҳои идоракунӣ](../09-dialogs-and-controls.md)
