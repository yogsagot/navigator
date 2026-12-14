<!-- source: b17231b80132 -->
# Label

Una didascalia che appartiene al controllo accanto: il `TLabel` di Turbo Vision. La sua lettera segnata, o un clic su
di essa, porta la tastiera nel controllo indicato dal suo `link`, e si illumina mentre quel controllo ha la tastiera.

![Due etichette accanto a due righe di input in una finestra di dialogo](../../en/widgets/shots/label.svg)

## Nel markup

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

`link` prende un `id` dello stesso documento. Una didascalia e la sua riga affiancate sono abbastanza comuni da avere
un widget tutto loro: [Field](field.md).

## In Python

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

## Proprietà

| Proprietà | Predefinito | Che cos'è |
|---|---|---|
| `text` | `""` | La didascalia, con un tratto `~A~` che segna la lettera che la raggiunge. |
| `align` | `"left"` | `left`, `center` oppure `right`. |
| `link` | `None` | Il controllo a cui appartiene questa didascalia; nel markup, un `id` dello stesso documento. |

## Tasti

| Tasto | Cosa fa |
|---|---|
| Alt+lettera | Porta la tastiera nel controllo collegato; la lettera è quella che segna `~` |

Un clic sull'etichetta fa lo stesso. L'etichetta stessa non prende mai la tastiera.

## Vedi anche

- [`Label` nel riferimento della libreria](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [Finestre di dialogo e controlli](../09-dialogs-and-controls.md)
