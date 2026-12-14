<!-- source: ae6b7e0dd26f -->
# ButtonRow

La fila de botones propia de un diálogo: todos los botones del mismo ancho, a dos celdas uno de otro, centrados. Un
[HorizontalLayout](horizontal-layout.md) que coloca los botones que, si no, un diálogo colocaría a mano.

![Un cuadro de diálogo con su propia fila de tres botones: Replace, Skip y Cancel](../../en/widgets/shots/button-row.svg)

## En el marcado

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Ask what to do with a file that is already there.
OverwriteDialog(Dialog):
    modal_width: 50
    modal_height: 8
    title: "Copy"
    buttons: "none"
    buttons_row: (replace, skip, abandon)

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "readme.txt is already there."

    ButtonRow:
        anchors:
            left: 0
            right: 0
            bottom: 2
        Button:
            id: replace
            text: "~R~eplace"
            default: True
            on_click: root.close("replace")
        Button:
            id: skip
            text: "~S~kip"
            on_click: root.close("skip")
        Button:
            id: abandon
            text: "Cancel"
            on_click: root.close(None)
```

`buttons: "none"` quita los OK y Cancel propios del diálogo; `buttons_row` enumera estos en su lugar, de modo que
quedan los últimos en el orden de tabulación, como quedarían los del diálogo.

## En Python

<!-- shot: 56x10 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="none", modal_width=50, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=46, text="readme.txt is already there.")
    row = ButtonRow(parent=dialog, x=0, y=4, width=50)
    Button("~R~eplace", parent=row, default=True)
    Button("~S~kip", parent=row)
    Button("Cancel", parent=row)
    return dialog
```

## Propiedades

| Propiedad | Predeterminado | Qué es |
|---|---|---|
| `button_width` | `11` | Las celdas que recibe cada botón (nueve de cara y marcadores, una de sombra, una de aire); `0` dimensiona cada uno según su título. |
| `spacing` | `2` | Las celdas entre dos botones. |
| `justify` | `"center"` | Dónde se sitúa la fila; nada crece, así que los botones quedan centrados. |

La fila tiene dos filas de alto salvo que diga otra cosa. El `basis` (y el `grow`) propio de un hijo en su `style:`
tiene preferencia sobre `button_width`, y un botón oculto cede su hueco para que los demás sigan centrados.

## Véase también

- [`ButtonRow` en la referencia de la biblioteca](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [Cuadros de diálogo y controles](../09-dialogs-and-controls.md)
