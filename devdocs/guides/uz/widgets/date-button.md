<!-- source: 2d50aa797923 -->
# DateButton

Sana satri yonidagi `▐↓▌` va u ochadigan `Calendar`: tanlaydigan kursorga ega Turbo Vision dagi `TCalendarView`.
Tugma oʻz satrini `date_format` boʻyicha oʻqiydi, oʻsha kunda (yoki bugun) ochiladi va tanlangan kunni satrga xuddi
shu yozilishda qaytarib yozadi. [DateField](date-field.md) -- sarlavha, satr va shu tugmaning birlashmasi.

![Kalendari ochilgan sana satri, 2026-yil mart oyida](../../en/widgets/shots/date-button.svg)

## Belgilashda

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

`link` tugma oʻqiydigan va toʻldiradigan satrni koʻrsatadi. Satrdagi Alt+Down kalendarni tugmaga bosish kabi
ochadi.

## Python da

<!-- shot: 44x22 -->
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

`button.open()` kalendarni koddan ochadi; u `Calendar` ni yoki satr sanani qabul qila olmasa `None` ni qaytaradi.

## Calendar

Kalendar bir oyni koʻrsatadi: yuqori qatorda ikki strelka orasida oy va yil, hafta kunlarining nomlari, olti hafta
va ularning ostida kursor ostidagi kun `date_format` boʻyicha yozilgan -- tanlash aynan shuni yozadi. Haftalar
dushanbadan boshlanadi (`first_weekday` yoki har bir kalendar uchun `CalendarView.default_first_weekday`). Oyga yoki
yilga bosish ularning roʻyxatini ochadi. `CalendarView` -- oʻsha panjaraning ramkasiz koʻrinishi, alohida oyna
uchun.

| `CalendarView` xususiyati | Standart | Nima u |
|---|---|---|
| `day` | `2000-01-01` | Kursor ostidagi kun; koʻrsatilgan oy uning oyi. |
| `first_weekday` | `0` | Birinchi ustunning hafta kuni: 0 -- dushanba, 6 -- yakshanba. |
| `date_format` | `""` | Haftalar ostidagi qator kunni qanday yozadi; boʻsh boʻlsa, bunday qator yoʻq. |
| `system` | `"gregorian"` | Panjara qaysi kalendarda: `navml.calendars.SYSTEMS` kaliti. |
| `label` | `""` | Haftalar ostidagi qator kunni qaysi kalendarda yozadi. |
| `compact` | `False` | Faqat oyda bor haftalar, yozilgan qator darhol ularning ostida. |

## Xususiyatlar

| Xususiyat | Standart | Nima u |
|---|---|---|
| `link` | `None` | Tugma oʻqiydigan va toʻldiradigan satr. |
| `date_format` | `"%d-%m-%Y"` | Satr sanani qanday yozadi, `strftime` direktivalarida. |

## Tugmalar

Satrda:

| Tugma | Nima qiladi |
|---|---|
| Alt+Down | Kalendarni ochadi |
| Up, Down | Sanani karet ostidagi oʻrin boʻyicha bir qadam oʻzgartiradi |

Kalendarda:

| Tugma | Nima qiladi |
|---|---|
| Left, Right, Up, Down | Bir kun, bir hafta |
| PgUp, PgDn | Bir oy |
| Ctrl+PgUp, Ctrl+PgDn | Bir yil |
| Home, End | Oyning birinchi va oxirgi kuni |
| T | Bugun |
| M, Y | Oylar yoki yillar roʻyxatini ochadi |
| Tab, Shift+Tab | Kunlar, oy va yil orasida |
| Enter, Space | Kunni tanlaydi: u satrga yoziladi |
| Esc | Satrni avvalgidek qoldirib yopadi |

Kunga bosish uni tanlaydi; strelkaga bosish yoki gʻildirak oyni almashtiradi.

## Shuningdek qarang

- [`DateButton` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md),
  [HistoryList](history-list.md)
- [Muloqot oynalari va boshqaruv elementlari](../09-dialogs-and-controls.md)
