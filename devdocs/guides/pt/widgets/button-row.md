<!-- source: ae6b7e0dd26f -->
# ButtonRow

A fileira de botões do próprio diálogo: todos os botões com a mesma largura, a duas células um do outro,
centralizados. Um [HorizontalLayout](horizontal-layout.md) que posiciona os botões que um diálogo, de outro modo,
posicionaria à mão.

![Uma caixa de diálogo com sua própria fileira de três botões: Replace, Skip e Cancel](../../en/widgets/shots/button-row.svg)

## Na marcação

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

`buttons: "none"` remove o OK e o Cancel do próprio diálogo; `buttons_row` lista estes no lugar deles, para que
fiquem por último na ordem de tabulação, como ficariam os do próprio diálogo.

## Em Python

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

## Propriedades

| Propriedade | Padrão | O que é |
|---|---|---|
| `button_width` | `11` | As células que cada botão recebe (nove de face e marcadores, uma de sombra, uma de folga); `0` dimensiona cada um pelo seu título. |
| `spacing` | `2` | As células entre dois botões. |
| `justify` | `"center"` | Onde a fileira fica; nada cresce, então os botões permanecem centralizados. |

A fileira tem duas linhas de altura, a menos que diga outra coisa. O `basis` (e o `grow`) de um filho em seu próprio
`style:` prevalece sobre `button_width`, e um botão oculto cede seu espaço para que os demais continuem centralizados.

## Veja também

- [`ButtonRow` na referência da biblioteca](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [Caixas de diálogo e controles](../09-dialogs-and-controls.md)
