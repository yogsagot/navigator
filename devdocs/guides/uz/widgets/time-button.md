<!-- source: 5f9aca1879be -->
# TimeButton

Vaqt satri yonidagi `▐↓▌` va u ochadigan `TimePicker`: soat, daqiqa va soniyalar yonma-yon turadigan, har birining
ustida va ostida strelka boʻlgan kichik soat yuzi. Tugma oʻz satrini `time_format` boʻyicha oʻqiydi, oʻsha vaqtda
(yoki hozirgi vaqtda) ochiladi va tanlangan vaqtni satrga xuddi shu yozilishda qaytarib yozadi.
[TimeField](time-field.md) -- sarlavha, satr va shu tugmaning birlashmasi.

![Tanlagichi 09:30:00 da ochilgan vaqt satri](../../en/widgets/shots/time-button.svg)

## Belgilashda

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

`link` tugma oʻqiydigan va toʻldiradigan satrni koʻrsatadi. Satrdagi Alt+Down tanlagichni tugmaga bosish kabi
ochadi.

## Python da

<!-- shot: 44x14 -->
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

`button.open()` tanlagichni koddan ochadi; u `TimePicker` ni yoki satr vaqtni qabul qila olmasa `None` ni
qaytaradi.

## TimePicker

| `TimePicker` xususiyati | Standart | Nima u |
|---|---|---|
| `values` | `(0, 0, 0)` | Soat, daqiqa va soniyalar, doim 24 soatlik. |
| `column` | `0` | Tugmalar ulardan qaysi birini oʻzgartiradi: 0, 1 yoki 2. |
| `seconds` | `True` | Soniyalar koʻrsatiladimi va oʻzgartiriladimi. |
| `twelve` | `False` | Soat 1 dan 12 gacha koʻrsatiladimi, oxirida `am`/`pm` ustuni bilan. |

Tugma `seconds` va `twelve` ni oʻz formatidan oladi: `%S` soniyalarni, `%p` esa `am`/`pm` ustunini koʻrsatadi.

## Xususiyatlar

| Xususiyat | Standart | Nima u |
|---|---|---|
| `link` | `None` | Tugma oʻqiydigan va toʻldiradigan satr. |
| `time_format` | `"%H:%M:%S"` | Satr vaqtni qanday yozadi, `strftime` direktivalarida. |

## Tugmalar

Satrda:

| Tugma | Nima qiladi |
|---|---|
| Alt+Down | Tanlagichni ochadi |
| Up, Down | Vaqtni karet ostidagi oʻrin boʻyicha bir qadam oʻzgartiradi |

Tanlagichda:

| Tugma | Nima qiladi |
|---|---|
| Left, Right, Tab, Shift+Tab | Soat, daqiqa yoki soniyalarni tanlaydi |
| Up, Down | Tanlanganini birga oʻzgartiradi, oxiridan boshiga aylanib |
| PgUp, PgDn | Uni oʻnga oʻzgartiradi |
| ikki raqam | Uni oʻrnatadi va keyingisiga oʻtadi |
| N | Hozir |
| A, P | Tushdan oldin yoki tushdan keyin, 12 soatlik yuzda |
| Enter | Tanlaydi: vaqt satrga yoziladi |
| Esc | Satrni avvalgidek qoldirib yopadi |

Raqamga bosish uni tanlaydi, `▲` yoki `▼` ga bosish uni oʻzgartiradi, raqam ustidagi gʻildirak esa oʻshani
oʻzgartiradi.

## Shuningdek qarang

- [`TimeButton` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [Muloqot oynalari va boshqaruv elementlari](../09-dialogs-and-controls.md)
