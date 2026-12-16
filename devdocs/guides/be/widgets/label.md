<!-- source: b17231b80132 -->
# Label

Подпіс, які належыць элементу кіравання побач з ім: `TLabel` з Turbo Vision. Яго пазначаная літара або пстрычка па
ім перадае клавіятуру элементу кіравання, які называе яго `link`, і ён падсвечваецца, пакуль у таго элемента
клавіятура.

![Дзве меткі побач з двума радкамі ўводу ў дыялогу](../../en/widgets/shots/label.svg)

## У разметцы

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

`link` прымае `id` з таго самага дакумента. Подпіс і яго радок побач сустракаюцца так часта, што для іх ёсць асобны
віджэт: [Field](field.md).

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

## Уласцівасці

| Уласцівасць | Па змаўчанні | Што гэта |
|---|---|---|
| `text` | `""` | Подпіс, у якім адзін фрагмент `~A~` пазначае літару, што да яго вядзе. |
| `align` | `"left"` | `left`, `center` або `right`. |
| `link` | `None` | Элемент кіравання, якому належыць гэты подпіс; у разметцы — `id` з таго самага дакумента. |

## Клавішы

| Клавіша | Што яна робіць |
|---|---|
| Alt+літара | Перадае клавіятуру звязанаму элементу кіравання; літара — тая, што пазначана `~` |

Пстрычка па метцы робіць тое самае. Сама метка ніколі не бярэ клавіятуру.

## Глядзіце таксама

- [`Label` у даведніку па бібліятэцы](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [Дыялогі і элементы кіравання](../09-dialogs-and-controls.md)
