<!-- source: 6d035ea79436 -->
# RadioButtons

Uma coluna de opções das quais exatamente uma é escolhida: o `TRadioButtons` do Turbo Vision. O seu `value` é o
índice da escolhida. Um [Cluster](cluster.md), como as [CheckBoxes](check-boxes.md).

![Três botões de opção em uma caixa de diálogo, o segundo escolhido](../../en/widgets/shots/radio-buttons.svg)

## Na marcação

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

#: How to sort.
SortDialog(Dialog):
    modal_width: 36
    modal_height: 10
    title: "Sort"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~S~ort by"
        link: order

    RadioButtons:
        id: order
        x: 13
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["~N~ame", "Si~z~e", "~D~ate"]
```

## Em Python

<!-- shot: 42x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons


def example() -> Dialog:
    dialog = Dialog(title="Sort", modal_width=36, modal_height=10)
    order = RadioButtons(parent=dialog, x=13, y=2, width=21, height=3,
                         items=["~N~ame", "Si~z~e", "~D~ate"], value=1)
    Label(parent=dialog, x=2, y=2, width=10, text="~S~ort by", link=order)
    return dialog
```

Leia a resposta como um índice ou como a sua legenda:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## Propriedades

| Propriedade | Padrão | O que é |
|---|---|---|
| `items` | `[]` | As legendas, cada uma com uma letra `~A~` opcional. |
| `value` | `0` | O índice do item escolhido. |
| `sel` | `0` | O item em que o teclado está; aqui, movê-lo também escolhe o item. |
| `enable_mask` | `-1` | Os itens que podem ser escolhidos, um bit cada; um bit zerado deixa o item acinzentado. |
| `tooltips` | `[]` | A dica de cada item, acompanhando `items`. |
| `choice` | | A legenda escolhida, sem a sua marca `~` (somente leitura). |

Mais linhas do que `height` comporta continuam em outra coluna.

## Teclas

| Tecla | O que faz |
|---|---|
| Up, Down, Home, End | Move e escolhe o item para onde moveu |
| Left, Right | A coluna seguinte, quando há várias |
| Space | Escolhe o item |
| Alt+letra, letra | Escolhe o item cuja legenda a marca |

Um clique escolhe o item sob o ponteiro.

## Veja também

- [`RadioButtons` na referência da biblioteca](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [Caixas de diálogo e controles](../09-dialogs-and-controls.md)
