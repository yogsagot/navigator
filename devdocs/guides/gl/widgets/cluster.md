<!-- source: 312ba75240ee -->
# Cluster

O que teñen en común unha columna de [caixas de verificación](check-boxes.md) e unha columna de
[botóns de opción](radio-buttons.md), o `TCluster` de Turbo Vision: un [Control](control.md) que pinta os seus
propios elementos, cada un un rótulo cunha marca diante, móvese entre eles coas frechas e responde á letra de cada
elemento. Fágalle unha subclase para unha escolla cunha regra propia; o que mostra a marca dun elemento e o que lle
fai Space son toda a diferenza da subclase.

![Unha caixa de diálogo onde se poden escoller dous ingredientes de cinco; con dous escollidos, o resto está en gris](../../en/widgets/shots/cluster.svg)

## En marcado

Unha subclase escrita en Python colócase no marcado como os clusters da biblioteca, cos `items` traducidos coma os
deles:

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

Importe a súa propia clase no seu lugar (`from myapp.picks import Picks`) cando estea nun módulo propio.

## En Python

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

A clase base fai o resto: as frechas saltan un elemento en gris, un clic ou unha letra non o escollen, e as marcas
veñen do aspecto da aplicación (`[X]`, `(•)` ou caixas). Un cluster máis baixo ca os seus elementos continúa nunha
segunda columna.

Un selector de tipo coincide polo nome da clase en toda a xerarquía, así que `Cluster::item:disabled` xa pon en gris
os elementos que non pode escoller; as súas cores son cousa súa, aquí nas cores de cluster da caixa de diálogo:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

Se lle fai unha subclase a `CheckBoxes` no seu lugar, herda tamén o seu aspecto.

## O que sobrescribe unha subclase

| Método | A resposta da clase base | Que decide |
|---|---|---|
| `chosen(index)` | `False` | Se o elemento está activado. |
| `toggle(index)` | nada | O que fan Space, un clic ou a letra do elemento. |
| `mark_index(index)` | `1` se está escollido, se non `0` | Cal das cinco marcas mostra: `[ ]`, `[X]`, `[?]`, `( )`, `(•)`. |
| `mark_states(index)` | `{"checked": chosen}` | Os estados polos que se dá estilo á parte `::mark`. |
| `item_enabled(index)` | o seu bit de `enable_mask` | Se se pode escoller. |

## Propiedades

| Propiedade | Por defecto | Que é |
|---|---|---|
| `items` | `[]` | Os rótulos, cada un cunha `~letra~` opcional. |
| `value` | `0` | O que está escollido; o seu significado é cousa da subclase (un bit por elemento, un índice). |
| `sel` | `0` | En que elemento está o teclado. Movelo non é escoller. |
| `enable_mask` | `-1` | Un bit por elemento: un bit a cero pono en gris. |
| `tooltips` | `[]` | Unha por elemento, ao par de `items`; `""` recorre á `tooltip` do cluster. |
| `look` (estilo) | `auto` | As marcas: `auto` segue a aplicación, ou un conxunto polo nome. |

Partes: `::item`, `::mark` e `::shortcut`, con `:selected` (o elemento do teclado mentres ten o foco) e `:disabled`.
Teclas: Up/Down moven, Left/Right moven unha columna, Home/End, Space alterna.

## Vexa tamén

- [`Cluster` na referencia da biblioteca](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) e [RadioButtons](radio-buttons.md), os dous da biblioteca
- [Control](control.md), a súa clase base
