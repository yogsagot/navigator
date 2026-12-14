<!-- source: 312ba75240ee -->
# Cluster

El que tenen en comú una columna de [caselles de selecció](check-boxes.md) i una columna de
[botons d'opció](radio-buttons.md), el `TCluster` de Turbo Vision: un [Control](control.md) que pinta els seus propis
elements, cadascun un rètol amb una marca al davant, que s'hi mou amb les fletxes i respon a la lletra de cada element.
Feu-ne una subclasse per a una elecció amb una regla pròpia; el que mostra la marca d'un element i el que hi fa Space
són tota la diferència de la subclasse.

![Un quadre de diàleg on es poden triar dos ingredients de cinc; amb dos de triats, la resta queden en gris](../../en/widgets/shots/cluster.svg)

## En marcatge

Una subclasse escrita en Python es col·loca en marcatge com els clústers de la biblioteca, amb els `items` traduïts
com els seus:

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

Importeu la vostra pròpia classe en el seu lloc (`from myapp.picks import Picks`) quan sigui en un mòdul propi.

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

La classe base fa la resta: les fletxes passen per damunt d'un element en gris, un clic o una lletra no el trien, i
les marques vénen de l'aspecte de l'aplicació (`[X]`, `(•)` o caixes). Un clúster més baix que els seus elements
continua en una segona columna.

Un selector de tipus coincideix pel nom de classe en tota la jerarquia, de manera que `Cluster::item:disabled` ja
posa en gris els elements que no pot triar; els colors són seus i els ha de donar ell, aquí amb els colors de clúster
del quadre de diàleg:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

Si en lloc d'això en feu una subclasse de `CheckBoxes`, n'hereteu també l'aspecte.

## Què sobreescriu una subclasse

| Mètode | La resposta de la classe base | Què decideix |
|---|---|---|
| `chosen(index)` | `False` | Si l'element està activat. |
| `toggle(index)` | res | Què fan Space, un clic o la lletra de l'element. |
| `mark_index(index)` | `1` si està triat, si no `0` | Quina de les cinc marques mostra: `[ ]`, `[X]`, `[?]`, `( )`, `(•)`. |
| `mark_states(index)` | `{"checked": chosen}` | Els estats segons els quals s'estila la part `::mark`. |
| `item_enabled(index)` | el seu bit d'`enable_mask` | Si es pot triar. |

## Propietats

| Propietat | Per defecte | Què és |
|---|---|---|
| `items` | `[]` | Els rètols, cadascun amb una `~lletra~` opcional. |
| `value` | `0` | Què hi ha triat; el seu significat és cosa de la subclasse (un bit per element, un índex). |
| `sel` | `0` | En quin element és el teclat. Moure'l no és triar. |
| `enable_mask` | `-1` | Un bit per element: un bit a zero el posa en gris. |
| `tooltips` | `[]` | Una per element, en paral·lel amb `items`; `""` recorre a la `tooltip` del clúster. |
| `look` (estil) | `auto` | Les marques: `auto` segueix l'aplicació, o bé un joc per nom. |

Parts: `::item`, `::mark` i `::shortcut`, amb `:selected` (l'element del teclat quan té el focus) i `:disabled`.
Tecles: Up/Down mouen, Left/Right mouen una columna, Home/End, Space commuta.

## Vegeu també

- [`Cluster` a la referència de la biblioteca](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) i [RadioButtons](radio-buttons.md), els dos de la biblioteca
- [Control](control.md), la seva classe base
