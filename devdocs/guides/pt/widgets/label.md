<!-- source: b17231b80132 -->
# Label

Uma legenda que pertence ao controle ao lado dela: o `TLabel` do Turbo Vision. A letra marcada, ou um clique nela, leva o teclado ao controle que o seu `link` indica, e ela se acende enquanto esse controle tem o teclado.

![Dois rótulos ao lado de duas linhas de entrada numa caixa de diálogo](../../en/widgets/shots/label.svg)

## Na marcação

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

`link` recebe um `id` do mesmo documento. Uma legenda e a sua linha lado a lado é comum o bastante para ter um widget próprio: [Field](field.md).

## Em Python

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

## Propriedades

| Propriedade | Padrão | O que é |
|---|---|---|
| `text` | `""` | A legenda, com um trecho `~A~` marcando a letra que a alcança. |
| `align` | `"left"` | `left`, `center` ou `right`. |
| `link` | `None` | O controle a que esta legenda pertence; na marcação, um `id` do mesmo documento. |

## Teclas

| Tecla | O que faz |
|---|---|
| Alt+letra | Leva o teclado ao controle vinculado, sendo a letra a que o `~` marca |

Um clique no rótulo faz o mesmo. O rótulo em si nunca recebe o teclado.

## Veja também

- [`Label` na referência da biblioteca](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [Caixas de diálogo e controles](../09-dialogs-and-controls.md)
