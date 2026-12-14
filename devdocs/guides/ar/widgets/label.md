<!-- source: b17231b80132 -->
# Label

تسمية تنتمي إلى عنصر التحكم الذي بجانبها: `TLabel` من Turbo Vision. حرفها المعلَّم، أو النقر عليها، يضع لوحة المفاتيح في عنصر التحكم الذي يسمّيه `link` الخاص بها، وتُضاء ما دام ذلك العنصر يملك لوحة المفاتيح.

![تسميتان بجانب سطري إدخال في مربع حوار](../../en/widgets/shots/label.svg)

## في الترميز

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask for a user and a host.
LoginDialog(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Log in"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~U~ser"
        link: user

    InputLine:
        id: user
        x: 11
        y: 2
        anchors:
            right: 2

    Label:
        x: 2
        y: 4
        width: 8
        text: "~H~ost"
        link: host

    InputLine:
        id: host
        x: 11
        y: 4
        anchors:
            right: 2
```

`link` يأخذ `id` من المستند نفسه. والتسمية وسطرها جنبا إلى جنب شائعان بما يكفي ليكون لهما ويدجت خاص: [Field](field.md).

## في Python

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Log in", modal_width=40, modal_height=10)
    user = InputLine(parent=dialog, x=11, y=2, width=27, value="juris")
    host = InputLine(parent=dialog, x=11, y=4, width=27)
    Label(parent=dialog, x=2, y=2, width=8, text="~U~ser", link=user)
    Label(parent=dialog, x=2, y=4, width=8, text="~H~ost", link=host)
    return dialog
```

## الخصائص

| الخاصية | القيمة الافتراضية | ما هي |
|---|---|---|
| `text` | `""` | التسمية، فيها مقطع `~A~` واحد يعلّم الحرف الذي يصل إليها. |
| `align` | `"left"` | `left` أو `center` أو `right`. |
| `link` | `None` | عنصر التحكم الذي تنتمي إليه هذه التسمية؛ في الترميز، `id` من المستند نفسه. |

## المفاتيح

| المفتاح | ما يفعله |
|---|---|
| Alt+letter | يضع لوحة المفاتيح في عنصر التحكم المربوط، والحرف هو الذي يعلّمه `~` |

والنقر على التسمية يفعل الشيء نفسه. أما التسمية نفسها فلا تأخذ لوحة المفاتيح أبدا.

## انظر أيضا

- [`Label` في مرجع المكتبة](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md)، [StaticText](static-text.md)، [InputLine](input-line.md)
- [مربعات الحوار وعناصر التحكم](../09-dialogs-and-controls.md)
