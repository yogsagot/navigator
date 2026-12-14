<!-- source: 61af99a2ba22 -->
# VerticalLayout

Filhos um embaixo do outro, de cima para baixo, cada um com a largura do layout. O layout calcula a altura de cada
filho, então seus filhos não recebem `y`, `height` nem `anchors`: cada um pede espaço com as dicas de estilo `basis` e
`grow`. Um layout não desenha nada por si mesmo.

![Uma coluna de linhas de entrada com rótulos e uma fileira de botões embaixo](../../en/widgets/shots/vertical-layout.svg)

## Na marcação

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.layout.vertical_layout import VerticalLayout

#: A column of captions and lines, then a row of buttons kept at the foot.
ConnectDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Connect"
    buttons: "none"

    VerticalLayout:
        x: 2
        y: 1
        anchors:
            right: 2
            bottom: 1

        Label:
            text: "~H~ost"
            link: host
            style:
                basis: 1
                grow: 0

        InputLine:
            id: host
            style:
                basis: 1
                grow: 0

        Label:
            text: "~U~ser"
            link: user
            style:
                basis: 1
                grow: 0

        InputLine:
            id: user
            style:
                basis: 1
                grow: 0

        #: Nothing in it: it takes the rows left over.
        Label:

        HorizontalLayout:
            spacing: 2
            justify: "center"
            style:
                basis: 2
                grow: 0

            Button:
                text: "~C~onnect"
                default: True
                style:
                    basis: 12
                    grow: 0

            Button:
                text: "Cancel"
                style:
                    basis: 10
                    grow: 0
```

Todo filho tem uma base fixa e `grow: 0`, exceto o rótulo vazio, que ocupa o que sobra: aumente a altura do diálogo e
os botões continuam embaixo. Um layout dentro de um layout é como se monta uma caixa com linhas e colunas.

## Em Python

<!-- shot: 46x14 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.layout.vertical_layout import VerticalLayout

FIXED = {"basis": 1, "grow": 0}


def example() -> Dialog:
    dialog = Dialog(title="Connect", modal_width=40, modal_height=12, buttons="none")
    column = VerticalLayout(parent=dialog, x=2, y=1, width=36, height=9)
    for caption, value in (("~H~ost", "example.org"), ("~U~ser", "guest")):
        line = InputLine(value=value, inline_style=FIXED)
        Label(parent=column, text=caption, link=line, inline_style=FIXED)
        column.add(line)
    Label(parent=column)                                      # grows: the rest
    buttons = HorizontalLayout(parent=column, spacing=2, justify="center",
                               inline_style={"basis": 2, "grow": 0})
    Button("~C~onnect", parent=buttons, default=True, inline_style={"basis": 12, "grow": 0})
    Button("Cancel", parent=buttons, inline_style={"basis": 10, "grow": 0})
    return dialog
```

## Propriedades

| Propriedade | Padrão | O que é |
|---|---|---|
| `spacing` | `0` | Linhas vazias entre dois filhos visíveis. |
| `justify` | `"start"` | `start`, `center` ou `end`: onde os filhos ficam quando nenhum deles cresce e eles não preenchem a coluna. |

Cada filho leva duas dicas de estilo, lidas pelo layout:

| Dica | Padrão | O que é |
|---|---|---|
| `basis` | `0` | As linhas que o filho pede, concedidas primeiro, em ordem. |
| `grow` | `1` | Seu peso no que sobra depois de concedidas todas as bases; `0` o mantém na sua base. |

Um filho oculto não recebe espaço nem espaçamento, então ocultar um fecha o vão. Um filho que fica sem linhas é
reduzido a nenhuma, em vez de espremer os que vêm antes dele.

## Veja também

- [`VerticalLayout` na referência da biblioteca](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Caixas de diálogo e controles](../09-dialogs-and-controls.md#layouts)
