<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

خطی که رقم‌هایش جاهای ثابت دارند: یک تاریخ، یک زمان، حالت یک فایل. جداکننده‌ها بخشی از خط‌اند و نمی‌توان روی
آن‌ها تایپ کرد؛ تنها یک رقم، در جایی که برای رقم است، وارد می‌شود. در زیر آن یک [InputLine](input-line.md) است،
پس هر جا که یک خط ورودی می‌نشیند آن هم می‌نشیند.

![دو خط نقاب‌دار در یک کادر گفتگو: یک تاریخ و حالت هشت‌هشتی یک فایل](../../en/widgets/shots/masked-line.svg)

## در نشانه‌گذاری

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine

#: Set a file's date and mode.
StampDialog(Dialog):
    modal_width: 36
    modal_height: 11
    title: "Stamp"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~D~ate"
        link: date

    MaskedLine:
        id: date
        x: 11
        y: 2
        width: 12
        mask: "99-99-9999"

    Label:
        x: 2
        y: 4
        width: 8
        text: "~M~ode"
        link: mode

    MaskedLine:
        id: mode
        x: 11
        y: 4
        width: 6
        mask: "9999"
        base: 8
```

`mask` شکل است: `9` جای یک رقم است، `A` جایی برای `a` یا `p` در `am`/`pm` زمان دوازده‌ساعته، و هر چیز دیگر همان‌گونه
که هست رسم می‌شود و از رویش گذشته می‌شود. `mask_for("%d-%m-%Y")` (در همان ماژول) نقابی را از یک قالب `strftime`
به دست می‌آورد.

## در Python

<!-- shot: 42x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine


def example() -> Dialog:
    dialog = Dialog(title="Stamp", modal_width=36, modal_height=11)
    date = MaskedLine(parent=dialog, x=11, y=2, width=12, mask="99-99-9999", value="31-12-1999")
    mode = MaskedLine(parent=dialog, x=11, y=4, width=6, mask="9999", base=8, value="0644")
    Label(parent=dialog, x=2, y=2, width=8, text="~D~ate", link=date)
    Label(parent=dialog, x=2, y=4, width=8, text="~M~ode", link=mode)
    return dialog
```

`value` کل متن است، با جداکننده‌ها. خط خالی تا وقتی رقمی وارد نشود خالی می‌ماند؛ پس از آن هر جای خالی یک فاصله
است، پس پیش از آنکه `value` را به عنوان تاریخ بخوانید آن را بررسی کنید.

## ویژگی‌ها

| ویژگی | پیش‌فرض | چیست |
|---|---|---|
| `mask` | `""` | شکل: `9` جای یک رقم، `A` جای `am`/`pm`، هر چیز دیگر یک نویسهٔ ثابت. |
| `base` | `10` | رقم‌هایی که یک جا می‌پذیرد، از `0` تا `base - 1`؛ برای حالت فایل هشت. |
| `page_keys` | `True` | آیا PgUp و PgDn جا را ده‌تا ده‌تا تغییر می‌دهند؛ اگر خاموش باشد، به بیرون واگذار می‌شوند. |
| `value` | `""` | متن، مانند متن [InputLine](input-line.md). |

## کلیدها

| کلید | کار آن |
|---|---|
| یک رقم | جای زیر مکان‌نمای متن را بازنویسی می‌کند؛ مکان‌نمای متن به جای بعدی می‌رود |
| `a`، `p` | جای `am`/`pm` را تنظیم می‌کند، مکان‌نمای متن هر جا که باشد |
| Left، Right، Home، End | جابه‌جایی میان جاها |
| Up، Down | عدد زیر مکان‌نمای متن را به اندازهٔ ارزش آن جا تغییر می‌دهد، با رقم نقلی و چرخش |
| PgUp، PgDn | تغییر به اندازهٔ ده برابر آن |
| Delete، Backspace | جای زیر مکان‌نمای متن را خالی می‌کند؛ سپس Backspace یک جا به عقب می‌رود |
| Alt+Down | گزینشگر دکمه‌اش را باز می‌کند، در یک [DateField](date-field.md) یا یک [TimeField](time-field.md) |

هر کلید دیگری، از جمله حرف‌ها و چسباندن، پذیرفته نمی‌شود، جز کلیدهای خود کادر گفتگو.

## همچنین ببینید

- [`MaskedLine` در مرجع کتابخانه](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md)، [DateField](date-field.md)، [TimeField](time-field.md)، [InputLine](input-line.md)
- [کادرهای گفتگو و کنترل‌ها](../09-dialogs-and-controls.md)
