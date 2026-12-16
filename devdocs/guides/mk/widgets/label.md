<!-- source: b17231b80132 -->
# Label

Натпис што ѝ припаѓа на контролата покрај него: `TLabel` на Turbo Vision. Неговата означена буква, или клик на него,
ја става тастатурата во контролата што ја именува неговиот `link`, а тој свети додека таа контрола ја има
тастатурата.

![Две ознаки покрај две линии за внес во дијалог](../../en/widgets/shots/label.svg)

## Во јазикот за означување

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

`link` прима `id` од истиот документ. Натпис и неговата линија една до друга се доволно чести за да имаат свој виџет:
[Field](field.md).

## Во Python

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

| Својство | Основно | Што е |
|---|---|---|
| `text` | `""` | Натписот, со една низа `~A~` што ја означува буквата што стигнува до него. |
| `align` | `"left"` | `left`, `center` или `right`. |
| `link` | `None` | Контролата на која ѝ припаѓа овој натпис; во јазикот за означување, `id` од истиот документ. |

## Тастери

| Тастер | Што прави |
|---|---|
| Alt+буква | Ја става тастатурата во поврзаната контрола; буквата е онаа што ја означува `~` |

Клик на ознаката го прави истото. Самата ознака никогаш не ја зема тастатурата.

## Видете исто така

- [`Label` во референцата за библиотеката](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [Дијалози и контроли](../09-dialogs-and-controls.md)
