<!-- source: 6d035ea79436 -->
# RadioButtons

عمود من الخيارات يؤخذ منها واحد بالضبط: `TRadioButtons` في Turbo Vision. قيمته `value` هي فهرس الخيار المأخوذ. وهو [Cluster](cluster.md)، كما هي [CheckBoxes](check-boxes.md).

![ثلاثة أزرار راديو في مربع حوار، الثاني منها مأخوذ](../../en/widgets/shots/radio-buttons.svg)

## في الترميز

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

#: How to sort.
SortDialog(Dialog):
    modal_width: 36
    modal_height: 10
    title: "Sort"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~S~ort by"
        link: order

    RadioButtons:
        id: order
        x: 13
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["~N~ame", "Si~z~e", "~D~ate"]
```

## في Python

<!-- shot: 42x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons


def example() -> Dialog:
    dialog = Dialog(title="Sort", modal_width=36, modal_height=10)
    order = RadioButtons(parent=dialog, x=13, y=2, width=21, height=3,
                         items=["~N~ame", "Si~z~e", "~D~ate"], value=1)
    Label(parent=dialog, x=2, y=2, width=10, text="~S~ort by", link=order)
    return dialog
```

اقرأ الإجابة فهرسا أو تسميةً:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## الخصائص

| الخاصية | القيمة الافتراضية | ما هي |
|---|---|---|
| `items` | `[]` | التسميات، لكل منها حرف `~A~` اختياري. |
| `value` | `0` | فهرس العنصر المأخوذ. |
| `sel` | `0` | العنصر الذي عليه لوحة المفاتيح؛ وتحريكه هنا يأخذ العنصر أيضا. |
| `enable_mask` | `-1` | العناصر التي يمكن أخذها، بت لكل عنصر؛ والبت المصفَّر يجعل العنصر رماديا. |
| `tooltips` | `[]` | تلميح كل عنصر، بترتيب `items`. |
| `choice` | | التسمية المأخوذة، بلا علامة `~` (للقراءة فقط). |

الصفوف التي تزيد على ما يتّسع له `height` تستمر في عمود آخر.

## المفاتيح

| المفتاح | ما يفعله |
|---|---|
| Up، Down، Home، End | التحرك، وأخذ العنصر الذي يُنتقل إليه |
| Left، Right | العمود التالي، حين تكون هناك عدة أعمدة |
| Space | أخذ العنصر |
| Alt+حرف، حرف | أخذ العنصر الذي تُبرز تسميته ذلك الحرف |

النقرة تأخذ العنصر الذي تحت المؤشر.

## انظر أيضا

- [`RadioButtons` في مرجع المكتبة](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md)، [ChoiceField](choice-field.md)، [Cluster](cluster.md)
- [مربعات الحوار وعناصر التحكم](../09-dialogs-and-controls.md)
