<!-- source: b17231b80132 -->
# Label

En tekst som hører til kontrollen ved siden av: Turbo Visions `TLabel`. Den markerte bokstaven, eller et klikk på den, setter tastaturet i kontrollen dens `link` angir, og den lyser opp mens den kontrollen har tastaturet.

![To etiketter ved siden av to inndatalinjer i en dialogboks](../../en/widgets/shots/label.svg)

## I markering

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

`link` tar en `id` fra samme dokument. En tekst og linjen dens side om side er så vanlig at den har en egen widget: [Field](field.md).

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

| Egenskap | Standard | Hva den er |
|---|---|---|
| `text` | `""` | Teksten, med én `~A~`-sekvens som markerer bokstaven som når den. |
| `align` | `"left"` | `left`, `center` eller `right`. |
| `link` | `None` | Kontrollen denne teksten hører til; i markering en `id` fra samme dokument. |

## Taster

| Tast | Hva den gjør |
|---|---|
| Alt+bokstav | Setter tastaturet i den koblede kontrollen, der bokstaven er den `~` markerer |

Et klikk på etiketten gjør det samme. Etiketten selv tar aldri tastaturet.

## Se også

- [`Label` i bibliotekreferansen](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [Dialogbokser og kontroller](../09-dialogs-and-controls.md)
