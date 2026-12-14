<!-- source: 9a294b3f4fbf -->
# DateField

عنوان، وسطر يحمل تاريخا، والزر `▐↓▌` الذي يُسقط تقويما يُختار منه التاريخ: هو [Field](field.md) زر سجلّه [DateButton](date-button.md). والسطر [MaskedLine](masked-line.md) فيه أرقام في المواضع التي يحددها `date_format`.

![حقل تاريخ يحمل 15-03-2026 في مربع حوار](../../en/widgets/shots/date-field.svg)

## في الترميز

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

خلافا لـ [Field](field.md)، ليس لـ `DateField` ارتفاع خاص به: اكتب `height: 1`. و`value` هو نص السطر، بالصيغة التي يكتب بها `date_format` التاريخ. اضبطه من Python (`dialog.due.value = "15-03-2026"`) واقرأه بالطريقة نفسها؛ ويحوّله `datetime.datetime.strptime(value, format)` إلى تاريخ.

## في Python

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

## الخصائص

| الخاصية | القيمة الافتراضية | ما هي |
|---|---|---|
| `label_text` | `""` | العنوان، وفيه مقطع `~A~` واحد. |
| `label_width` | `12` | عدد الأعمدة التي يأخذها العنوان قبل أن يبدأ السطر. |
| `date_format` | `"%d-%m-%Y"` | كيف يكتب السطر التاريخ، بموجِّهات `strftime`. |
| `value` | `""` | النص في السطر (اسم بديل لـ `value` الخاص بـ `MaskedLine` فيه). |

لأبنائه معرِّفات: `caption` (الـ [Label](label.md))، و`entry` (الـ [MaskedLine](masked-line.md))، و`picker` (الـ [DateButton](date-button.md)).

## المفاتيح

| المفتاح | ما يفعله |
|---|---|
| الأرقام | تُكتب فوق المواضع التي تحددها الصيغة |
| Up، Down | تغيّر التاريخ خطوة بحسب الموضع تحت المؤشر: يوما أو عشرة، شهرا أو عشرة، سنة حتى ألف |
| Alt+Down | يُسقط التقويم |
| Alt+حرف | الحرف المعلَّم في العنوان يضع التركيز على السطر |

تُرحَّل الخطوة كما في التقويم: `31-10-2026` ويوم واحد يصبح `01-11-2026`.

## انظر أيضا

- [`DateField` في مرجع المكتبة](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md)، [TimeField](time-field.md)، [MaskedField](masked-field.md)، [Field](field.md)
- [مربعات الحوار وعناصر التحكم](../09-dialogs-and-controls.md)
