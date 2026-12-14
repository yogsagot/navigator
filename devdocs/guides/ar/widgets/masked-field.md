<!-- source: 36b89890519f -->
# MaskedField

عنوان و[MaskedLine](masked-line.md) جنبا إلى جنب: أرقام في مواضع ثابتة، ولا شيء غيرها. شكل [Field](field.md)، بلا زر السجلّ.

![حقل بقناع في مربع حوار يحمل وقتا](../../en/widgets/shots/masked-field.svg)

## في الترميز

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

## في Python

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

يصل `value` إلى السطر الذي في الداخل (`field.entry.value`) في الاتجاهين.

## الخصائص

| الخاصية | القيمة الافتراضية | ما هي |
|---|---|---|
| `value` | `""` | النص في السطر (اسم بديل لـ `entry.value`). |
| `label_text` | `""` | العنوان، وفيه مقطع `~A~` واحد. |
| `label_width` | `12` | الأعمدة التي يأخذها العنوان قبل أن يبدأ السطر. |
| `mask` | `""` | الشكل: `9` موضع رقم، وأي شيء آخر حرف ثابت. |
| `base` | `10` | أي أرقام يقبلها الموضع، من `0` إلى `base - 1`. |
| `page_keys` | `True` | هل يغيّر PgUp وPgDn السطر بعشرة، أم يمرّران المفتاح إلى الخارج. |
| `key` | `""` | ما يحرّره الحقل، بالاسم، لصفحة تملأ حقولها وتجمعها. |

لأجزائه معرِّفات: `caption` (الـ `Label`) و`entry` (الـ `MaskedLine`).

## المفاتيح

يضع Alt+حرف لوحة المفاتيح في السطر؛ وكل مفتاح آخر هو مفتاح [MaskedLine](masked-line.md).

## انظر أيضا

- [`MaskedField` في مرجع المكتبة](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md)، [Field](field.md)، [DateField](date-field.md)، [TimeField](time-field.md)
- [مربعات الحوار وعناصر التحكم](../09-dialogs-and-controls.md)
