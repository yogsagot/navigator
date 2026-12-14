<!-- source: b17231b80132 -->
# Label

Eine Beschriftung, die zu dem Steuerelement daneben gehört: Turbo Visions `TLabel`. Ihr markierter Buchstabe oder
ein Klick auf sie setzt die Tastatur in das Steuerelement, das ihr `link` nennt, und sie leuchtet auf, solange dieses
Steuerelement die Tastatur hat.

![Zwei Beschriftungen neben zwei Eingabezeilen in einem Dialog](../../en/widgets/shots/label.svg)

## In Markup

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

`link` nimmt eine `id` aus demselben Dokument. Eine Beschriftung neben ihrer Zeile ist so häufig, dass es dafür ein
eigenes Widget gibt: [Field](field.md).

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

## Eigenschaften

| Eigenschaft | Standard | Bedeutung |
|---|---|---|
| `text` | `""` | Die Beschriftung, mit einem `~A~`-Abschnitt, der den Buchstaben markiert, der sie erreicht. |
| `align` | `"left"` | `left`, `center` oder `right`. |
| `link` | `None` | Das Steuerelement, zu dem diese Beschriftung gehört; im Markup eine `id` aus demselben Dokument. |

## Tasten

| Taste | Wirkung |
|---|---|
| Alt+Buchstabe | Setzt die Tastatur in das verknüpfte Steuerelement; der Buchstabe ist der, den `~` markiert |

Ein Klick auf die Beschriftung tut dasselbe. Die Beschriftung selbst nimmt nie die Tastatur.

## Siehe auch

- [`Label` in der Bibliotheksreferenz](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [Dialoge und Steuerelemente](../09-dialogs-and-controls.md)
