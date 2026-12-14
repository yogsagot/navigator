<!-- source: 150e2eb92d86 -->
# Spacer

Espaço vazio: um widget que preenche sua área com seu fundo e nada mais. Num layout, ele ocupa o espaço que sobra,
afastando seus vizinhos. Aqui ele mantém *Help* à esquerda de uma fileira de botões e *OK* e *Cancel* à direita.

![Uma caixa de diálogo com os botões afastados: Help à esquerda, OK e Cancel à direita](../../en/widgets/shots/spacer.svg)

## Na marcação

Os botões pedem sua largura (`basis`) e nenhuma parte do resto (`grow: 0`); o espaçador não diz nada, então ele
cresce.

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

## Em Python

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

## Propriedades

Nenhuma própria. Ele é desenhado com o fundo de seu estilo resolvido, então uma regra da folha de estilos ou um
`inline_style` pode colori-lo; num layout ele aceita as dicas `basis` e `grow` que qualquer filho aceita (`grow` é 1, a
menos que ele diga outra coisa).

`Spacer` é escrito só em Python: uma subclasse comum de `Widget` com um `render`, sem metade em marcação. É o menor
exemplo de um componente que é só Python.

## Veja também

- [`Spacer` na referência da biblioteca](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [Componentes](../08-components.md)
