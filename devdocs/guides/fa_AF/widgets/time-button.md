<!-- source: 5f9aca1879be -->
# TimeButton

دکمهٔ `▐↓▌` کنار یک خط زمان، و `TimePicker` که باز می‌کند: صفحهٔ ساعت کوچکی با ساعت‌ها، دقیقه‌ها و ثانیه‌ها کنار هم
و یک پیکان بالا و پایین هر کدام. دکمه خط خود را بر پایهٔ `time_format` می‌خواند، روی همان زمان (یا اکنون) باز می‌شود،
و زمان انتخاب‌شده را با همان نگارش به خط برمی‌گرداند. یک [TimeField](time-field.md) عنوان، خط و این دکمه را یک‌جا
دارد.

![یک خط زمان با انتخاب‌گر بازشده‌اش روی 09:30:00](../../en/widgets/shots/time-button.svg)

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

`link` خطی را نام می‌برد که دکمه می‌خواند و پر می‌کند. Alt+Down در خط، انتخاب‌گر را باز می‌کند، همان‌گونه که کلیک روی
دکمه می‌کند.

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

`button.open()` انتخاب‌گر را از کد باز می‌کند؛ `TimePicker` را برمی‌گرداند، یا `None` را وقتی خط نمی‌تواند زمان
بپذیرد.

## TimePicker

| ویژگی `TimePicker` | پیش‌فرض | چیست |
|---|---|---|
| `values` | `(0, 0, 0)` | ساعت‌ها، دقیقه‌ها و ثانیه‌ها، همیشه ۲۴ساعته. |
| `column` | `0` | کلیدها کدام یک از آن‌ها را گام‌به‌گام تغییر می‌دهند: 0، 1 یا 2. |
| `seconds` | `True` | آیا ثانیه‌ها نشان داده و تغییر داده می‌شوند. |
| `twelve` | `False` | آیا ساعت از 1 تا 12 نشان داده می‌شود، با ستون `am`/`pm` در آخر. |

دکمه `seconds` و `twelve` را از قالب خود تنظیم می‌کند: `%S` ثانیه‌ها را نشان می‌دهد، `%p` ستون `am`/`pm` را.

## ویژگی‌ها

| ویژگی | پیش‌فرض | چیست |
|---|---|---|
| `link` | `None` | خطی که دکمه می‌خواند و پر می‌کند. |
| `time_format` | `"%H:%M:%S"` | خط زمان را چگونه می‌نگارد، با دستورهای `strftime`. |

## کلیدها

در خط:

| کلید | کار آن |
|---|---|
| Alt+Down | انتخاب‌گر را باز می‌کند |
| Up، Down | زمان را به اندازهٔ جایگاه زیر مکان‌نمای متن یک گام تغییر می‌دهد |

در انتخاب‌گر:

| کلید | کار آن |
|---|---|
| Left، Right، Tab، Shift+Tab | ساعت‌ها، دقیقه‌ها یا ثانیه‌ها را برمی‌گزیند |
| Up، Down | بخش برگزیده را یکی‌یکی تغییر می‌دهد، با چرخش از آخر به اول |
| PgUp، PgDn | آن را ده‌تا‌ده‌تا تغییر می‌دهد |
| دو رقم | آن را تنظیم می‌کند و به بخش بعدی می‌رود |
| N | اکنون |
| A، P | صبح یا بعدازظهر، روی صفحهٔ ۱۲ساعته |
| Enter | انتخاب می‌کند: زمان به خط می‌رود |
| Esc | می‌بندد و خط را همان‌گونه که بود می‌گذارد |

کلیک روی یک عدد آن را برمی‌گزیند، کلیک روی `▲` یا `▼` آن را یک گام تغییر می‌دهد، و چرخ موس روی یک عدد همان را تغییر
می‌دهد.

## همچنین ببینید

- [`TimeButton` در مرجع کتابخانه](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md)، [DateButton](date-button.md)، [MaskedLine](masked-line.md)
- [کادرهای گفتگو و کنترل‌ها](../09-dialogs-and-controls.md)
