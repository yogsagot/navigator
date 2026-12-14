<!-- source: 312ba75240ee -->
# Cluster

Lo que tienen en común una columna de [casillas](check-boxes.md) y una columna de [botones de opción](radio-buttons.md), el `TCluster` de Turbo Vision: un [Control](control.md) que pinta sus propios elementos, cada uno un título con una marca delante, se mueve entre ellos con las flechas y responde a la letra de cada elemento. Se hereda de él para una elección con una regla propia; lo que muestra la marca de un elemento y lo que le hace Space son toda la diferencia de la subclase.

![Un cuadro de diálogo donde se pueden elegir dos ingredientes de cinco; con dos elegidos, el resto aparece en gris](../../en/widgets/shots/cluster.svg)

## En el marcado

Una subclase escrita en Python se coloca en el marcado igual que los clusters de la biblioteca, con sus `items` traducidos como los de ellos:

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

Importe su propia clase en su lugar (`from myapp.picks import Picks`) una vez que esté en un módulo propio.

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

La clase base hace el resto: las flechas saltan los elementos en gris, un clic o una letra no los toma, y las marcas salen del aspecto de la aplicación (`[X]`, `(•)` o recuadros). Un cluster más bajo que sus elementos continúa en una segunda columna.

Un selector de tipo coincide por nombre de clase en toda la jerarquía, así que `Cluster::item:disabled` ya pone en gris los elementos que no puede tomar; sus colores los da él mismo, aquí con los colores de cluster del cuadro de diálogo:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

Si se hereda de `CheckBoxes` en su lugar, también se hereda su aspecto.

## Qué sobrescribe una subclase

| Método | Respuesta de la clase base | Qué decide |
|---|---|---|
| `chosen(index)` | `False` | Si el elemento está activado. |
| `toggle(index)` | nada | Lo que hacen Space, un clic o la letra del elemento. |
| `mark_index(index)` | `1` si está elegido, si no `0` | Cuál de las cinco marcas muestra: `[ ]`, `[X]`, `[?]`, `( )`, `(•)`. |
| `mark_states(index)` | `{"checked": chosen}` | Los estados por los que se aplica estilo a la parte `::mark`. |
| `item_enabled(index)` | su bit de `enable_mask` | Si se puede elegir. |

## Propiedades

| Propiedad | Predeterminado | Qué es |
|---|---|---|
| `items` | `[]` | Los títulos, cada uno con una `~letter~` opcional. |
| `value` | `0` | Lo elegido; su significado es cosa de la subclase (un bit por elemento, un índice). |
| `sel` | `0` | En qué elemento está el teclado. Moverlo no es elegir. |
| `enable_mask` | `-1` | Un bit por elemento: un bit a cero lo pone en gris. |
| `tooltips` | `[]` | Uno por elemento, al paso de `items`; `""` recurre al `tooltip` del cluster. |
| `look` (estilo) | `auto` | Las marcas: `auto` sigue a la aplicación, o un conjunto por nombre. |

Partes: `::item`, `::mark` y `::shortcut`, con `:selected` (el elemento del teclado mientras tiene el foco) y `:disabled`. Teclas: Up/Down mueven, Left/Right mueven una columna, Home/End, Space alterna.

## Véase también

- [`Cluster` en la referencia de la biblioteca](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) y [RadioButtons](radio-buttons.md), los dos de la biblioteca
- [Control](control.md), su clase base
