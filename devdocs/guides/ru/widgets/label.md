<!-- source: b17231b80132 -->
# Label

Подпись, принадлежащая элементу управления рядом с ней: `TLabel` из Turbo Vision. Её отмеченная буква или щелчок по ней
переводит клавиатуру в элемент управления, который называет её `link`, и подпись подсвечивается, пока клавиатура у
этого элемента.

![Две подписи рядом с двумя строками ввода в диалоге](../../en/widgets/shots/label.svg)

## В разметке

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

`link` принимает `id` из того же документа. Подпись и строка рядом встречаются так часто, что для них есть отдельный
виджет: [Field](field.md).

## На Python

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

| Свойство | По умолчанию | Что это |
|---|---|---|
| `text` | `""` | Подпись, в которой один отрезок `~A~` отмечает букву, переводящую к ней. |
| `align` | `"left"` | `left`, `center` или `right`. |
| `link` | `None` | Элемент управления, которому принадлежит подпись; в разметке — `id` из того же документа. |

## Клавиши

| Клавиша | Что делает |
|---|---|
| Alt+буква | Переводит клавиатуру в связанный элемент управления; буква — та, что отмечена `~` |

Щелчок по подписи делает то же самое. Сама подпись клавиатуру никогда не принимает.

## См. также

- [`Label` в справочнике по библиотеке](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [Диалоги и элементы управления](../09-dialogs-and-controls.md)
