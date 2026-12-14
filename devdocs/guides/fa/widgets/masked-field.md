<!-- source: 36b89890519f -->
# MaskedField

یک عنوان و یک [MaskedLine](masked-line.md) کنار هم: رقم‌هایی در جاهای ثابت، و هیچ چیز دیگر. شکل
[Field](field.md)، بدون دکمهٔ تاریخچه.

![یک فیلد الگودار در یک کادر گفتگو که یک زمان را نگه می‌دارد](../../en/widgets/shots/masked-field.svg)

## در نشانه‌گذاری

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.masked_field import MaskedField

#: When to start.
StartDialog(Dialog):
    modal_width: 36
    modal_height: 9
    title: "Start"

    MaskedField:
        id: when
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~A~t"
        label_width: 6
        mask: "99:99"
```

## در Python

<!-- shot: 42x11 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.masked_field import MaskedField


def example() -> Dialog:
    dialog = Dialog(title="Start", modal_width=36, modal_height=9)
    when = MaskedField(parent=dialog, x=2, y=2, width=13, label_text="~A~t", label_width=6, mask="99:99")
    when.value = "23:59"
    return dialog
```

`value` در هر دو جهت به خط درونی (`field.entry.value`) می‌رسد.

## ویژگی‌ها

| ویژگی | پیش‌فرض | چیست |
|---|---|---|
| `value` | `""` | متن درون خط (نام مستعار `entry.value`). |
| `label_text` | `""` | عنوان، با یک بخش `~A~`. |
| `label_width` | `12` | ستون‌هایی که عنوان پیش از آغاز خط می‌گیرد. |
| `mask` | `""` | شکل: `9` جای یک رقم، هر چیز دیگر یک نویسهٔ ثابت. |
| `base` | `10` | اینکه هر جایگاه کدام رقم‌ها را می‌پذیرد، از `0` تا `base - 1`. |
| `page_keys` | `True` | اینکه PgUp و PgDn خط را ده‌تا‌ده‌تا جلو یا عقب ببرند، یا به بیرون واگذار شوند. |
| `key` | `""` | آنچه فیلد ویرایش می‌کند، با نام، برای صفحه‌ای که فیلدهایش را مقداردهی و گردآوری می‌کند. |

بخش‌هایش شناسه دارند: `caption` (`Label`) و `entry` (`MaskedLine`).

## کلیدها

Alt+حرف صفحه‌کلید را در خط می‌گذارد؛ هر کلید دیگر از آنِ [MaskedLine](masked-line.md) است.

## همچنین ببینید

- [`MaskedField` در مرجع کتابخانه](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md)، [Field](field.md)، [DateField](date-field.md)، [TimeField](time-field.md)
- [کادرهای گفتگو و کنترل‌ها](../09-dialogs-and-controls.md)
