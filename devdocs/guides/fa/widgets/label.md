<!-- source: b17231b80132 -->
# Label

عنوانی که به کنترل کنار خود تعلق دارد: `TLabel` در Turbo Vision. حرف علامت‌خورده‌اش، یا کلیک روی آن، صفحه‌کلید را
در کنترلی می‌گذارد که `link` آن نام می‌برد، و تا وقتی آن کنترل صفحه‌کلید را دارد روشن می‌شود.

![دو برچسب کنار دو خط ورودی در یک کادر گفتگو](../../en/widgets/shots/label.svg)

## در نشانه‌گذاری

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

`link` یک `id` از همان سند می‌گیرد. یک عنوان و خطش کنار هم آن‌قدر رایج است که ویجتی از آنِ خود دارد:
[Field](field.md).

## در Python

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

## ویژگی‌ها

| ویژگی | پیش‌فرض | چیست |
|---|---|---|
| `text` | `""` | عنوان، با یک بخش `~A~` که حرفی را که به آن می‌رسد نشان می‌دهد. |
| `align` | `"left"` | `left`، `center` یا `right`. |
| `link` | `None` | کنترلی که این عنوان به آن تعلق دارد؛ در نشانه‌گذاری، یک `id` از همان سند. |

## کلیدها

| کلید | کار آن |
|---|---|
| Alt+حرف | صفحه‌کلید را در کنترل پیوندشده می‌گذارد؛ حرف همانی است که `~` علامت می‌زند |

کلیک روی برچسب همین کار را می‌کند. خود برچسب هرگز صفحه‌کلید را نمی‌گیرد.

## همچنین ببینید

- [`Label` در مرجع کتابخانه](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md)، [StaticText](static-text.md)، [InputLine](input-line.md)
- [کادرهای گفتگو و کنترل‌ها](../09-dialogs-and-controls.md)
