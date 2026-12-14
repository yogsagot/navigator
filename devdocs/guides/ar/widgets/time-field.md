<!-- source: 2238d4e7a151 -->
# TimeField

تسمية، وسطر يحمل وقتا، والزر `▐↓▌` الذي يُسقط وجه ساعة لانتقاء وقت منه: [Field](field.md) زر سجلّه [TimeButton](time-button.md). والسطر [MaskedLine](masked-line.md) فيه أرقام في المواضع التي يعطيها إياها `time_format`.

![حقل وقت يحمل 09:30:00 في مربع حوار](../../en/widgets/shots/time-field.svg)

## في الترميز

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

مثل [DateField](date-field.md)، ليس لـ `TimeField` ارتفاع خاص به: اكتب `height: 1`. و`value` هي نص السطر بالصيغة التي يكتبها بها `time_format`؛ اضبطها بعد بناء الحقل.

الصيغة ذات الاثنتي عشرة ساعة (`%I:%M %p`) تُقرأ وتُكتب بـ `am`/`pm`؛ والصيغة التي ليس فيها `%S` تُسقط الثواني من وجه الساعة أيضا.

## في Python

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

## الخصائص

| الخاصية | القيمة الافتراضية | ما هي |
|---|---|---|
| `label_text` | `""` | التسمية، مع مقطع `~A~` واحد. |
| `label_width` | `12` | عدد الأعمدة التي تأخذها التسمية قبل أن يبدأ السطر. |
| `time_format` | `"%H:%M:%S"` | كيف يكتب السطر الوقت، بتوجيهات `strftime`. |
| `value` | `""` | النص الذي في السطر (اسم بديل لـ `value` في `MaskedLine` الخاص به). |

لأبنائه معرّفات: `caption` (الـ [Label](label.md))، و`entry` (الـ [MaskedLine](masked-line.md)) و`picker` (الـ [TimeButton](time-button.md)).

## المفاتيح

| المفتاح | ما يفعله |
|---|---|
| الأرقام | تُكتب فوق المواضع التي تعطيها إياها الصيغة |
| Up، Down | تغيير الوقت خطوةً بمقدار الموضع الذي تحت المؤشر النصي، دائرا حول اليوم |
| Alt+Down | إسقاط وجه الساعة |
| Alt+حرف | الحرف البارز في التسمية ينقل التركيز إلى السطر |

التغيير خطوةً يحمل كما تحمل الساعة: `23:59:30` زائد دقيقة هي `00:00:30`.

## انظر أيضا

- [`TimeField` في مرجع المكتبة](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md)، [DateField](date-field.md)، [MaskedField](masked-field.md)، [Field](field.md)
- [مربعات الحوار وعناصر التحكم](../09-dialogs-and-controls.md)
