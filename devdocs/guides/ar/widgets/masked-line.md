<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

سطر لأرقامه أماكن ثابتة: تاريخ، أو وقت، أو أذونات ملف. الفواصل جزء من السطر ولا يمكن الكتابة فوقها؛ ولا يدخل إلا رقم، في مكان مخصص لرقم. وتحته [InputLine](input-line.md)، فيقع حيث يقع ذلك.

![سطرا قناع في مربع حوار: تاريخ وأذونات ملف بالنظام الثماني](../../en/widgets/shots/masked-line.svg)

## في الترميز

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

`mask` هو الشكل: `9` مكان لرقم، و`A` مكان لحرف `a` أو `p` من `am`/`pm` في وقت بنظام 12 ساعة، وأي شيء آخر يُرسم كما هو ويُتخطى. و`mask_for("%d-%m-%Y")` (في الوحدة نفسها) يشتق قناعا من صيغة `strftime`.

## في Python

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

`value` هو النص كله، بالفواصل. ويبقى السطر الفارغ فارغا حتى يدخل رقم؛ وبعد ذلك يكون المكان الخالي مسافة، فافحص `value` قبل قراءته تاريخا.

## الخصائص

| الخاصية | القيمة الافتراضية | ما هي |
|---|---|---|
| `mask` | `""` | الشكل: `9` مكان رقم، و`A` مكان `am`/`pm`، وأي شيء آخر حرفي. |
| `base` | `10` | الأرقام التي يقبلها المكان، من `0` إلى `base - 1`؛ ثمانية لأذونات الملف. |
| `page_keys` | `True` | هل يغيّر PgUp وPgDn المكان بعشرة؛ وإن أُطفئ مُرِّرا إلى الخارج. |
| `value` | `""` | النص، كما في [InputLine](input-line.md). |

## المفاتيح

| المفتاح | ما يفعله |
|---|---|
| رقم | يكتب فوق المكان الذي تحت مؤشر الكتابة؛ وينتقل المؤشر إلى التالي |
| `a`، `p` | يضبط مكان `am`/`pm`، أينما كان مؤشر الكتابة |
| Left، Right، Home، End | التنقل بين الأماكن |
| Up، Down | تغيير الرقم الذي تحت مؤشر الكتابة بقيمة المكان، مع الحمل والالتفاف |
| PgUp، PgDn | التغيير بعشرة أضعاف ذلك |
| Delete، Backspace | إفراغ المكان الذي تحت مؤشر الكتابة؛ ثم يرجع Backspace خطوة |
| Alt+Down | يُسقط منتقي زره، في [DateField](date-field.md) أو [TimeField](time-field.md) |

كل مفتاح آخر مرفوض، بما فيه الحروف واللصق، عدا مفاتيح مربع الحوار نفسه.

## انظر أيضا

- [`MaskedLine` في مرجع المكتبة](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md)، [DateField](date-field.md)، [TimeField](time-field.md)، [InputLine](input-line.md)
- [مربعات الحوار وعناصر التحكم](../09-dialogs-and-controls.md)
