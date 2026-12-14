<!-- source: 150e2eb92d86 -->
# Spacer

Espacio vacío: un widget que llena su área con su fondo y nada más. En una disposición ocupa el espacio que sobra y
separa a sus vecinos. Aquí mantiene *Help* a la izquierda de una fila de botones, y *OK* y *Cancel* a la derecha.

![Un cuadro de diálogo con los botones separados: Help a la izquierda, OK y Cancel a la derecha](../../en/widgets/shots/spacer.svg)

## En el marcado

Los botones piden su ancho (`basis`) y ninguna parte del resto (`grow: 0`); el espaciador no dice nada, así que crece.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.spacer import Spacer

#: Buttons of its own, apart.
SaveDialog(Dialog):
    modal_width: 50
    modal_height: 8
    title: "Save"
    buttons: "none"

    StaticText:
        x: 2
        y: 2
        width: 46
        text: "Save the changes to readme.txt?"

    HorizontalLayout:
        x: 2
        y: 4
        width: 46
        height: 2
        spacing: 1

        Button:
            text: "~H~elp"
            style:
                basis: 10
                grow: 0
        Spacer:
        Button:
            text: "~O~K"
            default: True
            style:
                basis: 10
                grow: 0
        Button:
            text: "~C~ancel"
            style:
                basis: 10
                grow: 0
```

## En Python

<!-- shot: 56x10 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.spacer import Spacer


def example() -> Dialog:
    dialog = Dialog(title="Save", buttons="none", modal_width=50, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=46, text="Save the changes to readme.txt?")
    row = HorizontalLayout(parent=dialog, x=2, y=4, width=46, height=2, spacing=1)
    for caption in ("~H~elp", None, "~O~K", "~C~ancel"):
        if caption is None:
            Spacer(parent=row)                       # grows: the room between
        else:
            button = Button(caption, parent=row, default=caption == "~O~K")
            button.merge_style({"basis": 10, "grow": 0})
    return dialog
```

## Propiedades

Ninguna propia. Se pinta con el fondo de su estilo resuelto, así que una regla de la hoja de estilos o un
`inline_style` pueden colorearlo; en una disposición admite las indicaciones `basis` y `grow` que admite cualquier
hijo (`grow` vale 1 salvo que diga otra cosa).

`Spacer` está escrito solo en Python: una subclase corriente de `Widget` con un `render`, sin mitad de marcado. Es el
ejemplo más pequeño de un componente que es solo Python.

## Véase también

- [`Spacer` en la referencia de la biblioteca](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [Componentes](../08-components.md)
