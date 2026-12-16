<!-- source: b17231b80132 -->
# Label

Жанындагы башкаруу элементине таандык аталыш: Turbo Vision'дун `TLabel` классы. Анын белгиленген тамгасы же аны чыкылдатуу клавиатураны анын `link` касиети атаган башкаруу элементине өткөрөт, ал эми ошол элементте клавиатура турганда аталыш жарык болот.

![Диалогдогу эки киргизүү сабынын жанындагы эки аталыш](../../en/widgets/shots/label.svg)

## Белгилөөдө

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

`link` ошол эле документтеги `id` алат. Аталыш жана анын сабы катар турушу ушунчалык көп кездешкендиктен, анын өз виджети бар: [Field](field.md).

## Python'до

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

## Касиеттер

| Касиет | Демейки | Эмне |
|---|---|---|
| `text` | `""` | Аталыш; анда бир `~A~` бөлүгү ага жеткирүүчү тамганы белгилейт. |
| `align` | `"left"` | `left`, `center` же `right`. |
| `link` | `None` | Бул аталыш таандык башкаруу элементи; белгилөөдө ошол эле документтеги `id`. |

## Баскычтар

| Баскыч | Эмне кылат |
|---|---|
| Alt+тамга | Клавиатураны байланышкан башкаруу элементине өткөрөт; тамга — `~` белгилеген тамга |

Аталышты чыкылдатуу да ушундай кылат. Аталыштын өзү эч качан клавиатураны албайт.

## Ошондой эле караңыз

- [`Label` китепкананын маалымдамасында](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [Диалогдор жана башкаруу элементтери](../09-dialogs-and-controls.md)
