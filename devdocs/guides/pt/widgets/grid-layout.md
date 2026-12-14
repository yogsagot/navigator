<!-- source: 579f523063ca -->
# GridLayout

Filhos em células iguais, com um número fixo de colunas de largura, preenchidas linha por linha. Ele não desenha nada
por si: apenas posiciona os seus filhos, por isso é mostrado aqui segurando um teclado numérico de botões em uma caixa
de diálogo.

![Uma caixa de diálogo com nove botões em uma grade de três por três](../../en/widgets/shots/grid-layout.svg)

## Na marcação

Os filhos não recebem `x`, `y` nem tamanho: o layout dá uma célula a cada um. O próprio layout é posicionado como
qualquer outro filho da caixa de diálogo.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout

#: A keypad.
KeypadDialog(Dialog):
    modal_width: 34
    modal_height: 14
    title: "Keypad"
    buttons: "ok"

    GridLayout:
        id: keys
        x: 2
        y: 2
        width: 30
        height: 8
        columns: 3
        spacing: 1

        Button:
            text: "~7~"
        Button:
            text: "~8~"
        Button:
            text: "~9~"
        Button:
            text: "~4~"
        Button:
            text: "~5~"
        Button:
            text: "~6~"
        Button:
            text: "~1~"
        Button:
            text: "~2~"
        Button:
            text: "~3~"
```

## Em Python

<!-- shot: 40x16 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout


def example() -> Dialog:
    dialog = Dialog(title="Keypad", buttons="ok", modal_width=34, modal_height=14)
    keys = GridLayout(parent=dialog, x=2, y=2, width=30, height=8, columns=3, spacing=1)
    for digit in "789456123":
        Button(f"~{digit}~", parent=keys)
    return dialog
```

Um filho acrescentado depois (`keys.add(...)`) ou um ocultado (`button.visible = False`) reorganiza os demais: um
filho oculto não recebe célula.

## Propriedades

| Propriedade | Padrão | O que é |
|---|---|---|
| `columns` | `1` | Quantas células por linha. Há tantas linhas quantas os filhos visíveis precisarem. |
| `spacing` | `0` | Células vazias entre duas colunas e entre duas linhas. |

Toda coluna é tão larga quanto as outras e toda linha tão alta quanto as outras; as células que a divisão deixa de
sobra vão para as últimas colunas e linhas. Não há mesclagem de células nem tamanhos por coluna, e as indicações
`basis` e `grow` dos filhos são ignoradas.

## Veja também

- [`GridLayout` na referência da biblioteca](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md),
  [StackLayout](stack-layout.md)
- [Caixas de diálogo e controles](../09-dialogs-and-controls.md#layouts)
