<!-- source: 2238d4e7a151 -->
# TimeField

یک عنوان، خطی که یک زمان را نگه می‌دارد و دکمهٔ `▐↓▌` که صفحهٔ ساعتی را برای برگزیدن زمان باز می‌کند: یک [Field](field.md) که دکمهٔ تاریخچه‌اش یک [TimeButton](time-button.md) است. خط یک [MaskedLine](masked-line.md) است با رقم‌هایی در جاهایی که `time_format` به آن‌ها می‌دهد.

![یک فیلد زمان با مقدار 09:30:00 در یک کادر گفتگو](../../en/widgets/shots/time-field.svg)

## در نشانه‌گذاری

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.time_field import TimeField

#: Ask when the alarm rings.
AlarmDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Alarm"

    TimeField:
        id: rings
        x: 2
        y: 2
        width: 24
        height: 1
        label_text: "~R~ings at"
        label_width: 10
        time_format: "%H:%M:%S"
```

مانند یک [DateField](date-field.md)، یک `TimeField` بلندی از آنِ خود ندارد: `height: 1` را بنویسید. `value` متن خط به نگارش `time_format` است؛ پس از ساخته شدن فیلد مقدارش را بدهید.

یک قالب ۱۲ ساعته (`%I:%M %p`) با `am`/`pm` خوانده و نوشته می‌شود؛ قالبی بدون `%S` ثانیه‌ها را از صفحهٔ ساعت نیز کنار می‌گذارد.

## در Python

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.time_field import TimeField


def example() -> Dialog:
    dialog = Dialog(title="Alarm", modal_width=40, modal_height=8)
    rings = TimeField(parent=dialog, x=2, y=2, width=24, height=1, label_text="~R~ings at", label_width=10,
                      time_format="%H:%M:%S")
    rings.value = "09:30:00"    # an alias of the line's value: set once the field is built
    return dialog
```

## ویژگی‌ها

| ویژگی | پیش‌فرض | چیست |
|---|---|---|
| `label_text` | `""` | عنوان، با یک بخش `~A~`. |
| `label_width` | `12` | این‌که عنوان پیش از آغاز خط چند ستون می‌گیرد. |
| `time_format` | `"%H:%M:%S"` | این‌که خط زمان را چگونه می‌نگارد، با دستورهای `strftime`. |
| `value` | `""` | متن درون خط (نام مستعاری برای `value` در `MaskedLine` آن). |

فرزندانش شناسه دارند: `caption` (همان [Label](label.md))، `entry` (همان [MaskedLine](masked-line.md)) و `picker` (همان [TimeButton](time-button.md)).

## کلیدها

| کلید | کار آن |
|---|---|
| رقم‌ها | روی جاهایی که قالب به آن‌ها می‌دهد تایپ می‌شوند |
| Up، Down | زمان را به اندازهٔ جایگاه زیر مکان‌نمای متن یک گام تغییر می‌دهد، با چرخیدن دور شبانه‌روز |
| Alt+Down | باز کردن صفحهٔ ساعت |
| Alt+حرف | حرف برجستهٔ عنوان خط را فوکوس می‌دهد |

گام برداشتن مانند یک ساعت رقم را به جایگاه بعدی می‌برد: `23:59:30` به‌علاوهٔ یک دقیقه می‌شود `00:00:30`.

## همچنین ببینید

- [`TimeField` در مرجع کتابخانه](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md)، [DateField](date-field.md)، [MaskedField](masked-field.md)، [Field](field.md)
- [کادرهای گفتگو و کنترل‌ها](../09-dialogs-and-controls.md)
