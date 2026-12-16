<!-- source: 9a294b3f4fbf -->
# DateField

یک عنوان، خطی که یک تاریخ را نگه می‌دارد و دکمهٔ `▐↓▌` که تقویمی را برای برگزیدن تاریخ باز می‌کند: یک [Field](field.md) که دکمهٔ تاریخچه‌اش یک [DateButton](date-button.md) است. خط یک [MaskedLine](masked-line.md) است با رقم‌هایی در جاهایی که `date_format` به آن‌ها می‌دهد.

![یک فیلد تاریخ که 15-03-2026 را در یک کادر گفتگو نگه می‌دارد](../../en/widgets/shots/date-field.svg)

## در نشانه‌گذاری

```nml
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog

#: Ask when a task is due.
DueDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Due date"

    DateField:
        id: due
        x: 2
        y: 2
        width: 26
        height: 1
        label_text: "~D~ue on"
        label_width: 10
        date_format: "%d-%m-%Y"
```

برخلاف یک [Field](field.md)، `DateField` بلندی از خودش ندارد: `height: 1` بنویسید. `value` متن خط است، به نگارش `date_format`. آن را از Python مقداردهی کنید (`dialog.due.value = "15-03-2026"`) و به همان روش بازخوانی کنید؛ `datetime.datetime.strptime(value, format)` آن را به یک تاریخ تبدیل می‌کند.

## در Python

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Due date", modal_width=40, modal_height=8)
    due = DateField(parent=dialog, x=2, y=2, width=26, height=1, label_text="~D~ue on", label_width=10,
                    date_format="%d-%m-%Y")
    due.value = "15-03-2026"    # an alias of the line's value: set once the field is built
    return dialog
```

## ویژگی‌ها

| ویژگی | پیش‌فرض | چیست |
|---|---|---|
| `label_text` | `""` | عنوان، با یک بخش `~A~`. |
| `label_width` | `12` | چند ستون عنوان پیش از آغاز خط می‌گیرد. |
| `date_format` | `"%d-%m-%Y"` | خط یک تاریخ را چگونه می‌نویسد، با دستورهای `strftime`. |
| `value` | `""` | متن درون خط (نام مستعاری برای `value` در `MaskedLine` آن). |

فرزندانش شناسه دارند: `caption` (یک [Label](label.md))، `entry` (یک [MaskedLine](masked-line.md)) و `picker` (یک [DateButton](date-button.md)).

## کلیدها

| کلید | کار آن |
|---|---|
| رقم‌ها | روی جاهایی که قالب به آن‌ها می‌دهد تایپ می‌شوند |
| Up, Down | تاریخ را به اندازهٔ جای زیر مکان‌نمای متن گام می‌دهند: یک یا ده روز، یک یا ده ماه، یک سال تا هزار سال |
| Alt+Down | تقویم را باز می‌کند |
| Alt+حرف | حرف نشانه‌دار عنوان، خط را فوکوس می‌کند |

گام برداشتن مانند یک تقویم به بخش بعدی می‌رود: `31-10-2026` به اضافهٔ یک روز می‌شود `01-11-2026`.

## همچنین ببینید

- [`DateField` در مرجع کتابخانه](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md)، [TimeField](time-field.md)، [MaskedField](masked-field.md)، [Field](field.md)
- [کادرهای گفتگو و کنترل‌ها](../09-dialogs-and-controls.md)
