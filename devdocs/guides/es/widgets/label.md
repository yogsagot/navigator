<!-- source: b17231b80132 -->
# Label

Un título que pertenece al control que tiene al lado: el `TLabel` de Turbo Vision. Su letra marcada, o un clic en él, lleva el teclado al control que nombra su `link`, y se ilumina mientras ese control tiene el teclado.

![Dos etiquetas junto a dos líneas de entrada en un cuadro de diálogo](../../en/widgets/shots/label.svg)

## En el marcado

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

`link` toma un `id` del mismo documento. Un título y su línea uno al lado del otro es lo bastante habitual como para tener un widget propio: [Field](field.md).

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

| Propiedad | Predeterminado | Qué es |
|---|---|---|
| `text` | `""` | El título, con una secuencia `~A~` que marca la letra que lleva a él. |
| `align` | `"left"` | `left`, `center` o `right`. |
| `link` | `None` | El control al que pertenece este título; en el marcado, un `id` del mismo documento. |

## Teclas

| Tecla | Qué hace |
|---|---|
| Alt+letra | Lleva el teclado al control enlazado; la letra es la que marca `~` |

Un clic en la etiqueta hace lo mismo. La etiqueta en sí nunca toma el teclado.

## Véase también

- [`Label` en la referencia de la biblioteca](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [Cuadros de diálogo y controles](../09-dialogs-and-controls.md)
