<!-- source: c5561b764015 -->
# HorizontalLayout

Filhos lado a lado, da esquerda para a direita, cada um com a altura do layout. O layout calcula a largura de cada
filho, então seus filhos não recebem `x`, `width` nem `anchors`: cada um pede espaço com as dicas de estilo `basis` e
`grow`. Um layout não desenha nada por si mesmo.

![Uma linha de busca: um rótulo, uma linha de entrada que ocupa o resto e um botão](../../en/widgets/shots/horizontal-layout.svg)

## Na marcação

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout

#: A search row: the label and the button keep their size, the input line takes the rest.
SearchDialog(Dialog):
    modal_width: 50
    modal_height: 9
    title: "Search"
    buttons: "ok-cancel"

    HorizontalLayout:
        x: 2
        y: 2
        height: 1
        spacing: 1
        anchors:
            right: 2

        Label:
            text: "~F~ind"
            link: pattern
            style:
                basis: 5
                grow: 0

        InputLine:
            id: pattern

        Button:
            text: "~N~ext"
            flat: True
            style:
                basis: 10
                grow: 0
```

Estique o diálogo e só a linha de entrada cresce. Um filho que não diz nada tem `grow: 1` e divide o que sobra em
partes iguais com os irmãos. Uma regra de folha de estilos diz isso para uma classe inteira de uma vez:
`Dialog Button { basis: 10; grow: 0 }`.

Todo filho tem a altura do layout. A linha tem uma de altura, então o botão é `flat`, porque a sombra de um botão
precisa de uma segunda linha.

## Em Python

<!-- shot: 56x11 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=50, modal_height=9)
    row = HorizontalLayout(parent=dialog, x=2, y=2, width=46, height=1, spacing=1)
    pattern = InputLine(value="*.py")
    Label(parent=row, text="~F~ind", link=pattern, inline_style={"basis": 5, "grow": 0})
    row.add(pattern)
    Button("~N~ext", parent=row, flat=True, inline_style={"basis": 10, "grow": 0})
    return dialog
```

Num widget já construído, `merge_style({"basis": 10, "grow": 0})` acrescenta as dicas ao que ele já tem.

## Propriedades

| Propriedade | Padrão | O que é |
|---|---|---|
| `spacing` | `0` | Células vazias entre dois filhos visíveis. |
| `justify` | `"start"` | `start`, `center` ou `end`: onde os filhos ficam quando nenhum deles cresce e eles não preenchem a linha. |

Cada filho leva duas dicas de estilo, lidas pelo layout:

| Dica | Padrão | O que é |
|---|---|---|
| `basis` | `0` | As células que o filho pede, concedidas primeiro, em ordem. |
| `grow` | `1` | Seu peso no que sobra depois de concedidas todas as bases; `0` o mantém na sua base. |

Um filho oculto não recebe espaço nem espaçamento. Mudar o estilo de um filho ou ocultá-lo rearranja os demais.

## Veja também

- [`HorizontalLayout` na referência da biblioteca](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [Caixas de diálogo e controles](../09-dialogs-and-controls.md#layouts)
