<!-- source: 42c4982f6bf9 -->
# Field

عنوان والسطر الذي يسمّيه، جنبا إلى جنب، مع زر `▐↓▌` اختياري يُسقط الأسطر المكتوبة من قبل: [Label](label.md) و[InputLine](input-line.md) وزر [History](history-list.md) في صف واحد. هي الطريقة التي تطلب بها معظم مربعات الحوار سطرا واحدا من النص.

![حقلان في مربع حوار، للأول زر سجلّ](../../en/widgets/shots/field.svg)

## في الترميز

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Connect to a server.
ConnectDialog(Dialog):
    modal_width: 50
    modal_height: 11
    title: "Connect"

    Field:
        id: host
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~H~ost"
        label_width: 8
        history_id: "connect_host"

    Field:
        id: user
        y: 4
        anchors:
            left: 2
            right: 2
        label_text: "~U~ser"
        label_width: 8
```

ارتفاع الحقل صف واحد؛ لا تكتب `height: 1`. الأسطر المكتوبة في حقول لها `history_id` واحد تعرضها كلها؛ يسجّل OK السطر، ولا يسجّله Cancel.

## في Python

<!-- shot: 56x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Connect", modal_width=50, modal_height=11)
    host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8,
                 history_id="connect_host")
    host.value = "example.org"
    user = Field(parent=dialog, x=2, y=4, width=46, label_text="~U~ser", label_width=8)
    user.choices = ["root", "juris"]          # a fixed list instead of a history
    return dialog
```

يصل `value` إلى السطر الذي في الداخل (`field.entry.value`) في الاتجاهين؛ اقرأه من `accept()`.

## الخصائص

| الخاصية | القيمة الافتراضية | ما هي |
|---|---|---|
| `value` | `""` | النص في السطر (اسم بديل لـ `entry.value`). |
| `label_text` | `""` | العنوان، وفيه مقطع `~A~` واحد. |
| `label_width` | `12` | الأعمدة التي يأخذها العنوان قبل أن يبدأ السطر. |
| `history_id` | `""` | السجلّ الذي يحفظ فيه السطر؛ تسميته تُظهر الزر `▐↓▌`، الذي يأخذ ثلاثة أعمدة. |
| `choices` | `[]` | قائمة ثابتة يُسقطها الزر بدلا من السجلّ. |
| `key` | `""` | ما يحرّره الحقل، بالاسم، لصفحة تملأ حقولها وتجمعها. |

لأجزائه معرِّفات: `caption` (الـ `Label`)، و`entry` (الـ `InputLine`)، و`history` (الزر).

## المفاتيح

| المفتاح | ما يفعله |
|---|---|
| Alt+حرف | يضع لوحة المفاتيح في السطر، والحرف هو الذي يعلّمه العنوان |
| Down | يُسقط السجلّ أو الخيارات |

كل مفتاح آخر هو مفتاح [InputLine](input-line.md).

## انظر أيضا

- [`Field` في مرجع المكتبة](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md)، [Label](label.md)، [HistoryList](history-list.md)، [MaskedField](masked-field.md)
- [مربعات الحوار وعناصر التحكم](../09-dialogs-and-controls.md)
