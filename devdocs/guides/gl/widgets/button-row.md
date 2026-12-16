<!-- source: ae6b7e0dd26f -->
# ButtonRow

A fila de botóns propia dunha caixa de diálogo: todos os botóns da mesma anchura, a dúas celas de distancia,
centrados. Un [HorizontalLayout](horizontal-layout.md) que coloca os botóns que doutro xeito a caixa de diálogo
colocaría a man.

![Unha caixa de diálogo coa súa propia fila de tres botóns: Replace, Skip e Cancel](../../en/widgets/shots/button-row.svg)

## En marcado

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

`buttons: "none"` retira os botóns OK e Cancelar propios da caixa de diálogo; `buttons_row` lista estes no seu
lugar, de modo que van ao final da orde de tabulación como irían os propios da caixa.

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

| Propiedade | Por defecto | Que é |
|---|---|---|
| `button_width` | `11` | As celas que recibe cada botón (nove de cara e marcadores, unha de sombra, unha de aire); `0` dimensiona cada un segundo o seu rótulo. |
| `spacing` | `2` | As celas entre dous botóns. |
| `justify` | `"center"` | Onde se sitúa a fila; nada medra, así que os botóns quedan centrados. |

A fila ten dúas filas de alto salvo que diga outra cousa. O `basis` (e o `grow`) propio dun fillo no seu `style:`
ten prioridade sobre `button_width`, e un botón oculto cede o seu oco para que o resto quede centrado.

## Vexa tamén

- [`ButtonRow` na referencia da biblioteca](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [Caixas de diálogo e controis](../09-dialogs-and-controls.md)
