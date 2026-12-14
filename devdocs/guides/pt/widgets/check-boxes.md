<!-- source: ab11515117ab -->
# CheckBoxes

Uma coluna de caixas independentes de liga/desliga: o `TCheckBoxes` do Turbo Vision. Seu `value` é um único número,
um bit por item, de modo que três caixas marcadas na primeira e na última dão `0b101`. É um [Cluster](cluster.md),
como [RadioButtons](radio-buttons.md).

![Três caixas de seleção num diálogo, a primeira e a última marcadas, a do meio em estado misto](../../en/widgets/shots/check-boxes.svg)

## Na marcação

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: How to copy.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Copy"

    CheckBoxes:
        id: options
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"]
        tooltips: ["Keep the files' modes and owners", "", "Read each file back after writing it"]
```

Defina as marcas iniciais pelo Python, como um número: `dialog.options.value = 0b101`.

## Em Python

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=40, modal_height=10)
    CheckBoxes(parent=dialog, x=2, y=2, width=36, height=3,
               items=["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"],
               value=0b101, mixed=0b010)
    return dialog
```

Leia o resultado por bit ou por rótulo:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` mostra uma caixa como `[?]`, nem ligada nem desligada: um diálogo sobre várias coisas que divergem. Esse bit
fica desligado em `value`. Um pressionamento o leva a ligado; um bit em `tristate` pode voltar a `[?]` de novo.

## Propriedades

| Propriedade | Padrão | O que é |
|---|---|---|
| `items` | `[]` | Os rótulos, cada um com uma letra `~A~` opcional. |
| `value` | `0` | As caixas marcadas, o bit *i* para o item *i*. |
| `mixed` | `0` | As caixas mostradas como `[?]`. |
| `tristate` | `0` | As caixas que um pressionamento pode trazer de volta a `[?]`. |
| `sel` | `0` | O item em que o teclado está; movê-lo não marca nada. |
| `enable_mask` | `-1` | Os itens que podem ser alterados, um bit cada; um bit zerado deixa o item acinzentado. |
| `tooltips` | `[]` | A dica de cada item, em correspondência com `items`. |
| `checked` | | Os rótulos marcados, sem as marcas `~` (somente leitura). |

Linhas além do que `height` comporta continuam em outra coluna. As marcas seguem o `--marks` da aplicação (`[X]`,
`[■]`...) ou a propriedade de estilo `look`.

## Teclas

| Tecla | O que faz |
|---|---|
| Up, Down, Home, End | Movem entre os itens |
| Left, Right | A próxima coluna, quando há várias |
| Space | Marca ou desmarca o item |
| Alt+letra, letra | Marca ou desmarca o item cujo rótulo tem essa letra marcada |

Um clique marca o item sob o ponteiro.

## Veja também

- [`CheckBoxes` na referência da biblioteca](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [Caixas de diálogo e controles](../09-dialogs-and-controls.md)
