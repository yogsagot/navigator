<!-- source: ab11515117ab -->
# CheckBoxes

عمود من مربعات تشغيل/إيقاف مستقلة بعضها عن بعض: `TCheckBoxes` في Turbo Vision. قيمته `value` رقم واحد، بت لكل عنصر، فثلاثة مربعات أُشِّر أولها وآخرها تُقرأ `0b101`. وهو [Cluster](cluster.md)، كما هي [RadioButtons](radio-buttons.md).

![ثلاثة مربعات اختيار في مربع حوار، الأول والأخير مؤشَّران والأوسط مختلط](../../en/widgets/shots/check-boxes.svg)

## في الترميز

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: How to copy.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Copy"

    CheckBoxes:
        id: options
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"]
        tooltips: ["Keep the files' modes and owners", "", "Read each file back after writing it"]
```

اضبط التأشيرات الأولى من Python، رقما: `dialog.options.value = 0b101`.

## في Python

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=40, modal_height=10)
    CheckBoxes(parent=dialog, x=2, y=2, width=36, height=3,
               items=["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"],
               value=0b101, mixed=0b010)
    return dialog
```

واقرأها بالبت أو بالعنوان:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` يعرض المربع `[?]`، لا مشغَّلا ولا مطفأ: مربع حوار واحد على عدة أشياء لا تتفق. ومثل هذا البت مطفأ في `value`. والضغط ينقله إلى التشغيل؛ والبت الموجود في `tristate` يمكن أن يعود إلى `[?]` مرة أخرى.

## الخصائص

| الخاصية | القيمة الافتراضية | ما هي |
|---|---|---|
| `items` | `[]` | العناوين، لكل منها حرف `~A~` اختياري. |
| `value` | `0` | المربعات المؤشَّرة، البت *i* للعنصر *i*. |
| `mixed` | `0` | المربعات المعروضة `[?]`. |
| `tristate` | `0` | المربعات التي قد يعيدها الضغط إلى `[?]`. |
| `sel` | `0` | العنصر الذي تقف عليه لوحة المفاتيح؛ وتحريكه لا يؤشّر شيئا. |
| `enable_mask` | `-1` | العناصر القابلة للتغيير، بت لكل منها؛ والبت المصفَّر يجعل العنصر رماديا. |
| `tooltips` | `[]` | تلميح كل عنصر، بمحاذاة `items`. |
| `checked` | | العناوين المؤشَّرة دون علامات `~` (للقراءة فقط). |

الصفوف الزائدة عما يسعه `height` تستمر في عمود آخر. والعلامات تتبع `--marks` الخاص بالتطبيق (`[X]`، `[■]`...)، أو خاصية النمط `look`.

## المفاتيح

| المفتاح | ما يفعله |
|---|---|
| Up، Down، Home، End | التنقل بين العناصر |
| Left، Right | العمود التالي، حين تكون هناك عدة أعمدة |
| Space | تأشير العنصر أو إلغاء تأشيره |
| Alt+حرف، حرف | تأشير العنصر الذي يعلّم عنوانُه هذا الحرف أو إلغاء تأشيره |

النقرة تؤشّر العنصر الذي تحت مؤشر الفأرة.

## انظر أيضا

- [`CheckBoxes` في مرجع المكتبة](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md)، [Cluster](cluster.md)، [GroupBox](group-box.md)
- [مربعات الحوار وعناصر التحكم](../09-dialogs-and-controls.md)
