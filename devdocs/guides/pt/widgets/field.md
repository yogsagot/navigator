<!-- source: 42c4982f6bf9 -->
# Field

Um título e a linha que ele nomeia, lado a lado, com um botão `▐↓▌` opcional que abre as linhas digitadas antes:
um [Label](label.md), uma [InputLine](input-line.md) e um botão [History](history-list.md) numa fileira. É o modo como
a maioria das caixas de diálogo pede uma linha de texto.

![Dois campos numa caixa de diálogo, o primeiro com um botão de histórico](../../en/widgets/shots/field.svg)

## Na marcação

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Connect to a server.
ConnectDialog(Dialog):
    modal_width: 50
    modal_height: 11
    title: "Connect"

    Field:
        id: host
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~H~ost"
        label_width: 8
        history_id: "connect_host"

    Field:
        id: user
        y: 4
        anchors:
            left: 2
            right: 2
        label_text: "~U~ser"
        label_width: 8
```

Um campo tem uma linha de altura; não escreva `height: 1`. As linhas digitadas em campos de um mesmo `history_id` são
oferecidas por todos eles; OK registra a linha, Cancel não.

## Em Python

<!-- shot: 56x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Connect", modal_width=50, modal_height=11)
    host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8,
                 history_id="connect_host")
    host.value = "example.org"
    user = Field(parent=dialog, x=2, y=4, width=46, label_text="~U~ser", label_width=8)
    user.choices = ["root", "juris"]          # a fixed list instead of a history
    return dialog
```

`value` alcança a linha de dentro (`field.entry.value`) nos dois sentidos; leia-o em `accept()`.

## Propriedades

| Propriedade | Padrão | O que é |
|---|---|---|
| `value` | `""` | O texto da linha (um alias de `entry.value`). |
| `label_text` | `""` | O título, com um trecho `~A~`. |
| `label_width` | `12` | As colunas que o título ocupa antes de a linha começar. |
| `history_id` | `""` | O histórico em que a linha guarda o que foi digitado; dar um nome mostra o botão `▐↓▌`, que ocupa três colunas. |
| `choices` | `[]` | Uma lista fixa que o botão abre no lugar de um histórico. |
| `key` | `""` | O que o campo edita, por nome, para uma página que preenche e recolhe seus campos. |

Suas partes têm ids: `caption` (o `Label`), `entry` (a `InputLine`) e `history` (o botão).

## Teclas

| Tecla | O que faz |
|---|---|
| Alt+letra | Põe o teclado na linha, sendo a letra aquela que o título marca |
| Down | Abre o histórico ou as escolhas |

Todas as outras teclas são as da [InputLine](input-line.md).

## Veja também

- [`Field` na referência da biblioteca](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [Caixas de diálogo e controles](../09-dialogs-and-controls.md)
