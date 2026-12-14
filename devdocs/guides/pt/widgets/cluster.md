<!-- source: 312ba75240ee -->
# Cluster

O que uma coluna de [caixas de seleção](check-boxes.md) e uma coluna de [botões de opção](radio-buttons.md) têm em comum, o `TCluster` do Turbo Vision: um [Control](control.md) que desenha os próprios itens, cada um uma legenda com uma marca à frente, se move entre eles com as setas e responde à letra de cada item. Crie uma subclasse dele para uma escolha com regra própria; o que a marca de um item mostra e o que Space faz com ele são toda a diferença da subclasse.

![Uma caixa de diálogo onde se podem escolher duas coberturas de cinco; com duas escolhidas, as demais ficam acinzentadas](../../en/widgets/shots/cluster.svg)

## Na marcação

Uma subclasse escrita em Python é colocada na marcação como os clusters da biblioteca, com os `items` traduzidos como os deles:

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: Two of five, the cluster on this page's Python half standing in as CheckBoxes.
Toppings(Dialog):
    modal_width: 34
    modal_height: 12
    title: "Pizza"
    buttons: "ok"

    CheckBoxes:
        id: picks
        x: 3
        y: 2
        width: 28
        height: 5
        items: ["~C~heese", "~H~am", "~M~ushrooms", "~O~lives", "~P~ineapple"]
        value: 0b00101
```

Importe a sua própria classe no lugar dela (`from myapp.picks import Picks`) quando ela estiver num módulo próprio.

## Em Python

<!-- shot: 40x14 -->
```python
from navkit.reactive import reactive
from navml.widgets.dialog.cluster import Cluster
from navml.widgets.dialog.dialog import Dialog


class Picks(Cluster):
    """Check boxes that allow at most `limit` ticks: the rest grey out once that many are."""

    limit: int = reactive(2)

    def chosen(self, index: int) -> bool:
        return bool(self.value >> index & 1)

    def count(self) -> int:
        return bin(self.value).count("1")

    def item_enabled(self, index: int) -> bool:
        return super().item_enabled(index) and (self.chosen(index) or self.count() < self.limit)

    def toggle(self, index: int) -> None:
        self.value ^= 1 << index


def example() -> Dialog:
    dialog = Dialog(title="Pizza", buttons="ok", modal_width=34, modal_height=12)
    Picks(parent=dialog, x=3, y=2, width=28, height=5, limit=2, value=0b00101,
          items=["~C~heese", "~H~am", "~M~ushrooms", "~O~lives", "~P~ineapple"])
    return dialog
```

A base faz o resto: as setas passam por cima de um item acinzentado, um clique ou uma letra não o escolhe, e as marcas vêm da aparência da aplicação (`[X]`, `(•)` ou caixas). Um cluster mais baixo que os seus itens continua numa segunda coluna.

Um seletor de tipo casa pelo nome da classe em toda a hierarquia, então `Cluster::item:disabled` já acinzenta os itens que ele não pode escolher; as cores são dele para dar, aqui nas cores de cluster da caixa de diálogo:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

Crie uma subclasse de `CheckBoxes` em vez disso e você herda também a aparência dele.

## O que uma subclasse sobrescreve

| Método | A resposta da base | O que decide |
|---|---|---|
| `chosen(index)` | `False` | Se o item está ligado. |
| `toggle(index)` | nada | O que Space, um clique ou a letra do item fazem. |
| `mark_index(index)` | `1` se escolhido, senão `0` | Qual das cinco marcas ele mostra: `[ ]`, `[X]`, `[?]`, `( )`, `(•)`. |
| `mark_states(index)` | `{"checked": chosen}` | Os estados pelos quais a parte `::mark` é estilizada. |
| `item_enabled(index)` | o seu bit em `enable_mask` | Se ele pode ser escolhido. |

## Propriedades

| Propriedade | Padrão | O que é |
|---|---|---|
| `items` | `[]` | As legendas, cada uma com um `~letra~` opcional. |
| `value` | `0` | O que está escolhido; o significado é da subclasse (um bit por item, um índice). |
| `sel` | `0` | Em que item está o teclado. Movê-lo não é escolher. |
| `enable_mask` | `-1` | Um bit por item: um bit zerado o acinzenta. |
| `tooltips` | `[]` | Uma por item, em paralelo com `items`; `""` recorre ao `tooltip` do cluster. |
| `look` (estilo) | `auto` | As marcas: `auto` segue a aplicação, ou um conjunto pelo nome. |

Partes: `::item`, `::mark` e `::shortcut`, com `:selected` (o item do teclado enquanto tem o foco) e `:disabled`. Teclas: Up/Down movem, Left/Right movem uma coluna, Home/End, Space alterna.

## Veja também

- [`Cluster` na referência da biblioteca](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) e [RadioButtons](radio-buttons.md), os dois da biblioteca
- [Control](control.md), a sua base
