<!-- source: b17231b80132 -->
# Label

Натпис који припада контроли поред њега: Turbo Vision-ов `TLabel`. Његово означено слово, или клик на њега, ставља
тастатуру у контролу коју именује његов `link`, а он се истиче док та контрола има тастатуру.

![Два натписа поред два реда за унос у дијалогу](../../en/widgets/shots/label.svg)

## У означавању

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

`link` прима `id` из истог документа. Натпис и његов ред један поред другог су довољно чести да имају сопствени
виџет: [Field](field.md).

## У Python-у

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

## Својства

| Својство | Подразумевано | Шта је |
|---|---|---|
| `text` | `""` | Натпис, са једним низом `~A~` који означава слово којим се до њега стиже. |
| `align` | `"left"` | `left`, `center` или `right`. |
| `link` | `None` | Контрола којој овај натпис припада; у означавању, `id` из истог документа. |

## Тастери

| Тастер | Шта ради |
|---|---|
| Alt+слово | Ставља тастатуру у повезану контролу; слово је оно које означава `~` |

Клик на натпис ради исто. Сам натпис никада не узима тастатуру.

## Видети такође

- [`Label` у референтном приручнику библиотеке](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [Дијалози и контроле](../09-dialogs-and-controls.md)
