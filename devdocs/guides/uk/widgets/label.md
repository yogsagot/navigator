<!-- source: b17231b80132 -->
# Label

Надпис, що належить елементу керування поруч із ним: `TLabel` з Turbo Vision. Його позначена літера або клацання на ньому переводить клавіатуру на елемент керування, названий у `link`, і він підсвічується, поки цей елемент має клавіатуру.

![Два надписи поруч із двома рядками введення в діалозі](../../en/widgets/shots/label.svg)

## У розмітці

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

`link` приймає `id` з того самого документа. Надпис і рядок поруч трапляються досить часто, щоб мати власний віджет: [Field](field.md).

## У Python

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

## Властивості

| Властивість | Типово | Що це |
|---|---|---|
| `text` | `""` | Надпис з однією ділянкою `~A~`, що позначає літеру, яка до нього веде. |
| `align` | `"left"` | `left`, `center` або `right`. |
| `link` | `None` | Елемент керування, якому належить цей надпис; у розмітці — `id` з того самого документа. |

## Клавіші

| Клавіша | Що робить |
|---|---|
| Alt+літера | Переводить клавіатуру на пов'язаний елемент керування; літера — та, яку позначає `~` |

Клацання надпису робить те саме. Сам надпис ніколи не отримує клавіатуру.

## Див. також

- [`Label` у довіднику бібліотеки](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [Діалоги та елементи керування](../09-dialogs-and-controls.md)
