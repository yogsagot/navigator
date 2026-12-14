<!-- source: 9e5d10a7bc22 -->
# GroupBox

Uma moldura simples com título em volta de controles relacionados, como as caixas que as *Informações do sistema* do
DOS Navigator desenhavam: a visão emoldurada do Turbo Vision com um rótulo na linha de cima. Ela nunca recebe o
teclado; os controles dentro dela, sim.

![Uma caixa de grupo com o título Options em volta de duas caixas de seleção](../../en/widgets/shots/group-box.svg)

## Na marcação

Os filhos são posicionados nas coordenadas da própria caixa; a moldura ocupa a linha e a coluna externas de cada
lado, então a primeira célula livre é `x: 1`, `y: 1`.

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.group_box import GroupBox

#: Choose how to search.
SearchDialog(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Search"

    GroupBox:
        x: 2
        y: 2
        height: 4
        anchors:
            right: 2
        title: "~O~ptions"

        CheckBoxes:
            id: options
            x: 1
            y: 1
            height: 2
            anchors:
                right: 1
            items: ["~C~ase sensitive", "~W~hole words"]
```

## Em Python

<!-- shot: 44x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.group_box import GroupBox


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=40, modal_height=10)
    box = GroupBox(parent=dialog, x=2, y=2, width=36, height=4, title="~O~ptions")
    CheckBoxes(parent=box, x=1, y=1, width=34, height=2, items=["~C~ase sensitive", "~W~hole words"])
    return dialog
```

## Propriedades

| Propriedade | Padrão | O que é |
|---|---|---|
| `title` | `""` | O rótulo na borda de cima, duas células para dentro, com um espaço de cada lado; um trecho `~A~` é desenhado na cor de atalho. Vazio: sem rótulo. |

| Propriedade de estilo | Padrão | O que é |
|---|---|---|
| `border` | `single` | Os caracteres da moldura: um dos conjuntos de caracteres de caixa (`single`, `double`...). |

Suas partes são `title` e `shortcut`, para uma folha de estilos colorir o rótulo e a letra marcada.

## Veja também

- [`GroupBox` na referência da biblioteca](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [Folhas de estilos](../06-stylesheets.md)
