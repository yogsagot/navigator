<!-- source: 5f9aca1879be -->
# TimeButton

دکمهٔ `▐↓▌` کنار یک خط زمان، و `TimePicker` که باز می‌کند: صفحهٔ ساعتی کوچک با ساعت، دقیقه و ثانیه کنار هم و یک
پیکان بالا و پایین هر کدام. دکمه خطش را بر اساس `time_format` می‌خواند، روی همان زمان (یا اکنون) باز می‌شود، و زمان
انتخاب‌شده را با همان نگارش در خط برمی‌گرداند. یک [TimeField](time-field.md) یک عنوان، یک خط و همین دکمه است در یک
ویجت.

![یک خط زمان با انتخابگر بازشده‌اش روی 09:30:00](../../en/widgets/shots/time-button.svg)

## در نشانه‌گذاری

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

`link` خطی را نام می‌برد که دکمه می‌خواند و پر می‌کند. Alt+Down درون خط انتخابگر را باز می‌کند، همان‌گونه که کلیک
روی دکمه.

## در Python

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

`button.open()` انتخابگر را از کد باز می‌کند؛ `TimePicker` را برمی‌گرداند، یا `None` وقتی خط نتواند زمان بگیرد.

## TimePicker

| ویژگی `TimePicker` | پیش‌فرض | چیست |
|---|---|---|
| `values` | `(0, 0, 0)` | ساعت، دقیقه و ثانیه، همیشه 24 ساعته. |
| `column` | `0` | کلیدها کدام‌یک را گام می‌برند: 0، 1 یا 2. |
| `seconds` | `True` | آیا ثانیه‌ها نشان داده و گام برده می‌شوند. |
| `twelve` | `False` | آیا ساعت از 1 تا 12 نشان داده می‌شود، با ستون `am`/`pm` در آخر. |

دکمه `seconds` و `twelve` را از قالبش تنظیم می‌کند: `%S` ثانیه‌ها را نشان می‌دهد، `%p` ستون `am`/`pm` را.

## ویژگی‌ها

| ویژگی | پیش‌فرض | چیست |
|---|---|---|
| `link` | `None` | خطی که دکمه می‌خواند و پر می‌کند. |
| `time_format` | `"%H:%M:%S"` | خط زمان را چگونه می‌نویسد، با دستورهای `strftime`. |

## کلیدها

درون خط:

| کلید | کار آن |
|---|---|
| Alt+Down | باز کردن انتخابگر |
| Up، Down | گام برداشتن زمان به اندازهٔ جایگاهی که زیر مکان‌نمای متن است |

درون انتخابگر:

| کلید | کار آن |
|---|---|
| Left، Right، Tab، Shift+Tab | برگزیدن ساعت، دقیقه یا ثانیه |
| Up، Down | گام برداشتن بخش برگزیده یکی‌یکی، با چرخش به ابتدا |
| PgUp، PgDn | گام برداشتن آن ده‌تا‌ده‌تا |
| دو رقم | تنظیم آن، و رفتن به بعدی |
| N | اکنون |
| A، P | پیش از ظهر یا بعد از ظهر، روی صفحهٔ 12 ساعته |
| Enter | انتخاب: زمان در خط نوشته می‌شود |
| Esc | بستن، و خط همان‌گونه که بود می‌ماند |

کلیک روی یک عدد آن را برمی‌گزیند، کلیک روی `▲` یا `▼` آن را گام می‌برد، و چرخ ماوس روی یک عدد همان را گام می‌برد.

## همچنین ببینید

- [`TimeButton` در مرجع کتابخانه](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md)، [DateButton](date-button.md)، [MaskedLine](masked-line.md)
- [کادرهای گفتگو و کنترل‌ها](../09-dialogs-and-controls.md)
