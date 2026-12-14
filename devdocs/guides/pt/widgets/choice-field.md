<!-- source: 5cc31465d886 -->
# ChoiceField

Uma legenda, um [ChoiceLine](choice-line.md) e o botão `▐↓▌` que abre as escolhas dele, numa só fileira: um [Field](field.md) cujo valor só pode ser um de uma lista fixa. Feito só de marcação, um `HorizontalLayout` de três.

![Dois campos de escolha numa caixa de diálogo, proprietário "root" e grupo "staff"](../../en/widgets/shots/choice-field.svg)

## Na marcação

```nml
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog

#: Give a file to another user and group.
OwnerDialog(Dialog):
    modal_width: 44
    modal_height: 10
    title: "Owner"

    ChoiceField:
        id: owner
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~O~wner"
        label_width: 8
        choices: ["root", "daemon", "www-data", "nobody"]

    ChoiceField:
        id: group
        y: 4
        anchors:
            left: 2
            right: 2
        label_text: "~G~roup"
        label_width: 8
        choices: ["root", "staff", "users"]
```

## Em Python

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=44, modal_height=10)
    owner = ChoiceField(parent=dialog, x=2, y=2, width=40, label_text="~O~wner", label_width=8)
    owner.choices = ["root", "daemon", "www-data", "nobody"]
    owner.value = "root"
    group = ChoiceField(parent=dialog, x=2, y=4, width=40, label_text="~G~roup", label_width=8)
    group.choices = ["root", "staff", "users"]
    group.value = "staff"
    return dialog
```

`value` e `choices` são aliases dos da linha e do botão, de modo que quem chama nunca precisa mexer por dentro: `dialog.owner.value`. Um alias só alcança o seu alvo depois que o campo construiu os filhos, então defina-os depois de construí-lo, não como argumentos nomeados do construtor.

## Propriedades

| Propriedade | Padrão | O que é |
|---|---|---|
| `label_text` | `""` | A legenda, com uma letra `~A~` que dá o foco à linha. |
| `label_width` | `12` | As colunas que a legenda ocupa antes da linha. |
| `value` | `""` | O texto da linha: um dos `choices`, ou aquilo com que foi preenchida. |
| `choices` | `[]` | O que o botão abre. |
| `key` | `""` | O que ele edita, pelo nome, para uma página que preenche e recolhe os seus campos. |

Ele tem uma linha de altura; não escreva `height: 1` nele. Os filhos são `caption`, `entry` e `history`.

## Teclas

As do [ChoiceLine](choice-line.md): toda tecla exceto Tab, Shift+Tab, Esc, Up, Down e Alt+letra abre a lista, e uma tecla imprimível busca nela. Alt e a letra da legenda levam o teclado à linha.

## Veja também

- [`ChoiceField` na referência da biblioteca](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [Caixas de diálogo e controles](../09-dialogs-and-controls.md)
