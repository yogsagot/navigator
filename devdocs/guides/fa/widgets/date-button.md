<!-- source: 2d50aa797923 -->
# DateButton

دکمهٔ `▐↓▌` کنار یک خط تاریخ، و `Calendar` که باز می‌کند: `TCalendarView` در Turbo Vision با مکان‌نمایی که انتخاب
می‌کند. دکمه خطش را بر اساس `date_format` می‌خواند، روی همان روز (یا امروز) باز می‌شود، و روز انتخاب‌شده را با همان
نگارش در خط برمی‌گرداند. یک [DateField](date-field.md) یک عنوان، یک خط و همین دکمه است در یک ویجت.

![یک خط تاریخ با تقویم بازشده‌اش، روی مارس 2026](../../en/widgets/shots/date-button.svg)

## در نشانه‌گذاری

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

`link` خطی را نام می‌برد که دکمه می‌خواند و پر می‌کند. Alt+Down درون خط تقویم را باز می‌کند، همان‌گونه که کلیک روی
دکمه.

## در Python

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

`button.open()` تقویم را از کد باز می‌کند؛ `Calendar` را برمی‌گرداند، یا `None` وقتی خط نتواند تاریخ بگیرد.

## Calendar

تقویم یک ماه را نشان می‌دهد: ماه و سال میان دو پیکان در ردیف بالا، نام روزهای هفته، شش هفته، و زیر آن‌ها روزی که
مکان‌نما روی آن است با نگارش `date_format` -- آنچه انتخاب کردن خواهد نوشت. هفته‌ها از دوشنبه آغاز می‌شوند
(`first_weekday`، یا `CalendarView.default_first_weekday` برای همهٔ تقویم‌ها). کلیک روی ماه یا سال فهرستی از آن‌ها
را باز می‌کند. `CalendarView` همین شبکه است بدون قاب، برای پنجره‌ای از آنِ خودش.

| ویژگی `CalendarView` | پیش‌فرض | چیست |
|---|---|---|
| `day` | `2000-01-01` | روزی که مکان‌نما روی آن است؛ ماهِ نشان‌داده‌شده ماهِ همین روز است. |
| `first_weekday` | `0` | روز هفتهٔ ستون اول: 0 دوشنبه است، 6 یکشنبه. |
| `date_format` | `""` | ردیف زیر هفته‌ها روز را چگونه می‌نویسد؛ اگر خالی باشد، چنین ردیفی نیست. |
| `system` | `"gregorian"` | تقویمی که شبکه در آن است، کلیدی از `navml.calendars.SYSTEMS`. |
| `label` | `""` | تقویمی که ردیف زیر هفته‌ها روز را در آن می‌نویسد. |
| `compact` | `False` | فقط هفته‌هایی که ماه دارد، با ردیف نوشته‌شده درست زیر آن‌ها. |

## ویژگی‌ها

| ویژگی | پیش‌فرض | چیست |
|---|---|---|
| `link` | `None` | خطی که دکمه می‌خواند و پر می‌کند. |
| `date_format` | `"%d-%m-%Y"` | خط تاریخ را چگونه می‌نویسد، با دستورهای `strftime`. |

## کلیدها

درون خط:

| کلید | کار آن |
|---|---|
| Alt+Down | باز کردن تقویم |
| Up، Down | گام برداشتن تاریخ به اندازهٔ جایگاهی که زیر مکان‌نمای متن است |

درون تقویم:

| کلید | کار آن |
|---|---|
| Left، Right، Up، Down | یک روز، یک هفته |
| PgUp، PgDn | یک ماه |
| Ctrl+PgUp، Ctrl+PgDn | یک سال |
| Home، End | نخستین و واپسین روز ماه |
| T | امروز |
| M، Y | باز کردن فهرست ماه‌ها یا سال‌ها |
| Tab، Shift+Tab | جابه‌جایی میان روزها، ماه و سال |
| Enter، Space | انتخاب روز: در خط نوشته می‌شود |
| Esc | بستن، و خط همان‌گونه که بود می‌ماند |

کلیک روی یک روز آن را انتخاب می‌کند؛ کلیک روی یک پیکان، یا چرخ ماوس، ماه را عوض می‌کند.

## همچنین ببینید

- [`DateButton` در مرجع کتابخانه](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md)، [TimeButton](time-button.md)، [MaskedLine](masked-line.md)،
  [HistoryList](history-list.md)
- [کادرهای گفتگو و کنترل‌ها](../09-dialogs-and-controls.md)
