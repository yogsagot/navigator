<!-- source: 5cc31465d886 -->
# ChoiceField

تسمية و[ChoiceLine](choice-line.md) والزر `▐↓▌` الذي يُسقط خياراته، في صف واحد: [Field](field.md) لا تكون قيمته إلا واحدة من قائمة ثابتة. مكتوب بالترميز وحده، `HorizontalLayout` من ثلاثة.

![حقلا اختيار في مربع حوار، المالك "root" والمجموعة "staff"](../../en/widgets/shots/choice-field.svg)

## في الترميز

```nml
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog

#: Give a file to another user and group.
OwnerDialog(Dialog):
    modal_width: 44
    modal_height: 10
    title: "Owner"

    ChoiceField:
        id: owner
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~O~wner"
        label_width: 8
        choices: ["root", "daemon", "www-data", "nobody"]

    ChoiceField:
        id: group
        y: 4
        anchors:
            left: 2
            right: 2
        label_text: "~G~roup"
        label_width: 8
        choices: ["root", "staff", "users"]
```

## في Python

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=44, modal_height=10)
    owner = ChoiceField(parent=dialog, x=2, y=2, width=40, label_text="~O~wner", label_width=8)
    owner.choices = ["root", "daemon", "www-data", "nobody"]
    owner.value = "root"
    group = ChoiceField(parent=dialog, x=2, y=4, width=40, label_text="~G~roup", label_width=8)
    group.choices = ["root", "staff", "users"]
    group.value = "staff"
    return dialog
```

`value` و`choices` اسمان بديلان لخاصيتي السطر والزر، فلا يحتاج المستدعي إلى الوصول إلى داخله: `dialog.owner.value`. لا يصل الاسم البديل إلى هدفه إلا بعد أن يبني الحقل أبناءه، فاضبطهما بعد إنشائه، لا كوسائط كلمات مفتاحية للمُنشئ.

## الخصائص

| الخاصية | القيمة الافتراضية | ما هي |
|---|---|---|
| `label_text` | `""` | التسمية، فيها حرف `~A~` واحد يضع التركيز في السطر. |
| `label_width` | `12` | الأعمدة التي تأخذها التسمية قبل السطر. |
| `value` | `""` | النص في السطر: واحد من `choices`، أو ما بُذر به. |
| `choices` | `[]` | ما يُسقطه الزر. |
| `key` | `""` | ما يحرّره، بالاسم، لصفحة تبذر حقولها وتجمعها. |

ارتفاعه صف واحد؛ لا تكتب `height: 1` تحته. أبناؤه هم `caption` و`entry` و`history`.

## المفاتيح

كمفاتيح [ChoiceLine](choice-line.md): كل مفتاح عدا Tab وShift+Tab وEsc وUp وDown وAlt+حرف يُسقط القائمة، والمفتاح القابل للطباعة يبحث فيها. Alt مع حرف التسمية يضع لوحة المفاتيح في السطر.

## انظر أيضا

- [`ChoiceField` في مرجع المكتبة](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md)، [Field](field.md)، [DropDown](drop-down.md)
- [مربعات الحوار وعناصر التحكم](../09-dialogs-and-controls.md)
