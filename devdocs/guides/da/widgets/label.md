<!-- source: b17231b80132 -->
# Label

En tekst, der hører til kontrolelementet ved siden af den: Turbo Visions `TLabel`. Dens markerede bogstav, eller et
klik på den, sætter tastaturet i det kontrolelement, som dens `link` navngiver, og den lyser op, mens det
kontrolelement har tastaturet.

![To labels ved siden af to inputlinjer i en dialogboks](../../en/widgets/shots/label.svg)

## I markup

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

`link` tager et `id` fra samme dokument. En tekst og dens linje side om side er så almindeligt, at det har sin egen
widget: [Field](field.md).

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

## Egenskaber

| Egenskab | Standard | Hvad den er |
|---|---|---|
| `text` | `""` | Teksten, med ét `~A~`-stykke, der markerer det bogstav, som når den. |
| `align` | `"left"` | `left`, `center` eller `right`. |
| `link` | `None` | Det kontrolelement, teksten hører til; i markup et `id` fra samme dokument. |

## Taster

| Tast | Hvad den gør |
|---|---|
| Alt+bogstav | Sætter tastaturet i det tilknyttede kontrolelement; bogstavet er det, `~` markerer |

Et klik på labelen gør det samme. Labelen selv tager aldrig tastaturet.

## Se også

- [`Label` i biblioteksreferencen](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [Dialogbokse og kontrolelementer](../09-dialogs-and-controls.md)
