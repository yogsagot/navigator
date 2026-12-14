<!-- source: c5da391243bf -->
# InputLine

سطر واحد من النص القابل للتحرير، فيه مؤشر كتابة: `TInputLine` في Turbo Vision. يكون عادة في مربع حوار، وكثيرا داخل [Field](field.md)، الذي يضيف عنوانا وزر سجلّ.

![سطر إدخال في مربع حوار، يحمل "readme.txt"](../../en/widgets/shots/input-line.svg)

## في الترميز

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask for a new name.
RenameDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Rename"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~N~ew name"
        link: new_name

    InputLine:
        id: new_name
        x: 13
        y: 2
        anchors:
            right: 2
        max_length: 255
```

يُعطى `value` قيمة أولية ولا يُربط أبدا: فالويدجت يُسند إليه عند كل ضغطة مفتاح. أعطه نصا أوليا من Python (`dialog.new_name.value = "readme.txt"`) أو وسيطا مسمّى للمُنشئ.

## في Python

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Rename", modal_width=40, modal_height=8)
    name = InputLine(parent=dialog, x=13, y=2, width=25, value="readme.txt", max_length=255)
    Label(parent=dialog, x=2, y=2, width=10, text="~N~ew name", link=name)
    return dialog
```

اقرأ النص من `accept()` أو بعد أن يجيب مربع الحوار: `name.value`.

## الخصائص

| الخاصية | القيمة الافتراضية | ما هي |
|---|---|---|
| `value` | `""` | النص. يُعطى قيمة أولية، ولا يُربط أبدا. |
| `max_length` | `0` | أطول نص يقبله؛ و`0` بلا حد. |
| `password` | `False` | يعرض كل حرف `*` ولا ينسخ منه شيئا. |

## المفاتيح

| المفتاح | ما يفعله |
|---|---|
| Left، Right، Home، End | تحريك مؤشر الكتابة؛ وCtrl+Left/Right كلمةً كلمة؛ ومع Shift تحديد |
| Backspace، Delete | حذف حرف، أو التحديد |
| Ctrl+Insert، Ctrl+C | نسخ التحديد |
| Shift+Insert، Ctrl+V | لصق |
| Down | إسقاط السجلّ، حين يكون للسطر سجلّ |

الضغط يضع مؤشر الكتابة تحت مؤشر الفأرة، والسحب يحدد، والنقر المزدوج يحدد كلمة.

## انظر أيضا

- [`InputLine` في مرجع المكتبة](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md)، [MaskedLine](masked-line.md)، [HexLine](hex-line.md)
- [مربعات الحوار وعناصر التحكم](../09-dialogs-and-controls.md)
