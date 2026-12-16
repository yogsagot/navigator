<!-- source: b17231b80132 -->
# Label

Un rótulo que pertence ao control que ten ao carón: o `TLabel` de Turbo Vision. A súa letra marcada, ou un clic
nel, pon o teclado no control que nomea o seu `link`, e ilumínase mentres ese control ten o teclado.

![Dous rótulos ao carón de dúas liñas de entrada nunha caixa de diálogo](../../en/widgets/shots/label.svg)

## En marcado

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

`link` toma un `id` do mesmo documento. Un rótulo e a súa liña lado a lado é algo tan común que ten un widget propio:
[Field](field.md).

## En Python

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

## Propiedades

| Propiedade | Por defecto | Que é |
|---|---|---|
| `text` | `""` | O rótulo, cun tramo `~A~` que marca a letra que chega a el. |
| `align` | `"left"` | `left`, `center` ou `right`. |
| `link` | `None` | O control ao que pertence este rótulo; no marcado, un `id` do mesmo documento. |

## Teclas

| Tecla | Que fai |
|---|---|
| Alt+letra | Pon o teclado no control vinculado; a letra é a que marca `~` |

Un clic no rótulo fai o mesmo. O rótulo nunca toma el mesmo o teclado.

## Vexa tamén

- [`Label` na referencia da biblioteca](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [Caixas de diálogo e controis](../09-dialogs-and-controls.md)
