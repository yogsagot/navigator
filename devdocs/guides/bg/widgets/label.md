<!-- source: b17231b80132 -->
# Label

Надпис, който принадлежи на контролата до него: `TLabel` на Turbo Vision. Отбелязаната му буква или щракване върху
него поставя клавиатурата в контролата, посочена от неговия `link`, и той светва, докато тази контрола има
клавиатурата.

![Два надписа до два реда за въвеждане в диалогов прозорец](../../en/widgets/shots/label.svg)

## В маркирането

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

`link` приема `id` от същия документ. Надпис и ред един до друг са достатъчно често срещани, за да имат собствен
уиджет: [Field](field.md).

## В Python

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

## Свойства

| Свойство | По подразбиране | Какво е |
|---|---|---|
| `text` | `""` | Надписът, с една поредица `~A~`, която отбелязва буквата, достигаща до него. |
| `align` | `"left"` | `left`, `center` или `right`. |
| `link` | `None` | Контролата, на която принадлежи този надпис; в маркирането `id` от същия документ. |

## Клавиши

| Клавиш | Какво прави |
|---|---|
| Alt+буква | Поставя клавиатурата в свързаната контрола; буквата е онази, която отбелязва `~` |

Щракване върху надписа прави същото. Самият надпис никога не взема клавиатурата.

## Вижте също

- [`Label` в справочника на библиотеката](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [Диалогови прозорци и контроли](../09-dialogs-and-controls.md)
