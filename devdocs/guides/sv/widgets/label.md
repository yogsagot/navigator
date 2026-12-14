<!-- source: b17231b80132 -->
# Label

En rubrik som hör till kontrollen bredvid: Turbo Visions `TLabel`. Dess markerade bokstav, eller ett klick på den,
sätter tangentbordet i den kontroll som dess `link` anger, och den lyser upp medan den kontrollen har tangentbordet.

![Två etiketter bredvid två inmatningsrader i en dialogruta](../../en/widgets/shots/label.svg)

## I märkspråket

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

`link` tar ett `id` från samma dokument. En rubrik och dess rad sida vid sida är så vanligt att det har en egen widget:
[Field](field.md).

## I Python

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

## Egenskaper

| Egenskap | Standard | Vad det är |
|---|---|---|
| `text` | `""` | Rubriken, med en `~A~`-följd som markerar bokstaven som når den. |
| `align` | `"left"` | `left`, `center` eller `right`. |
| `link` | `None` | Kontrollen som rubriken hör till; i märkspråket ett `id` från samma dokument. |

## Tangenter

| Tangent | Vad den gör |
|---|---|
| Alt+bokstav | Sätter tangentbordet i den länkade kontrollen; bokstaven är den som `~` markerar |

Ett klick på etiketten gör detsamma. Etiketten själv tar aldrig tangentbordet.

## Se även

- [`Label` i biblioteksreferensen](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [Dialogrutor och kontroller](../09-dialogs-and-controls.md)
