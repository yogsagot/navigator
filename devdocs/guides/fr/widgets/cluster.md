<!-- source: 312ba75240ee -->
# Cluster

Ce qu'une colonne de [cases à cocher](check-boxes.md) et une colonne de [boutons radio](radio-buttons.md) ont en
commun, le `TCluster` de Turbo Vision : un [Control](control.md) qui dessine lui-même ses éléments, chacun une légende
précédée d'une marque, s'y déplace avec les flèches et répond à la lettre de chaque élément. Dérivez-en une sous-classe
pour un choix qui a sa propre règle ; ce que montre la marque d'un élément et ce que Space lui fait constituent toute
la différence de la sous-classe.

![Une boîte de dialogue où l'on peut choisir deux garnitures sur cinq ; deux étant choisies, les autres sont grisées](../../en/widgets/shots/cluster.svg)

## En balisage

Une sous-classe écrite en Python se place dans le balisage comme les clusters de la bibliothèque, ses `items` traduits
comme les leurs :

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

Importez votre propre classe à sa place (`from myapp.picks import Picks`) une fois qu'elle est dans un module à elle.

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

La classe de base fait le reste : les flèches sautent un élément grisé, un clic ou une lettre ne le prend pas, et les
marques viennent de l'apparence de l'application (`[X]`, `(•)`, ou des cases). Un cluster plus court que ses éléments
continue sur une deuxième colonne.

Un sélecteur de type correspond par nom de classe sur toute la hiérarchie, si bien que `Cluster::item:disabled` grise
déjà les éléments qu'il ne peut pas prendre ; ses couleurs, c'est à lui de les donner, ici celles des clusters de la
boîte de dialogue :

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

Dérivez plutôt de `CheckBoxes` et vous héritez aussi de son apparence.

## Ce qu'une sous-classe redéfinit

| Méthode | La réponse de la classe de base | Ce qu'elle décide |
|---|---|---|
| `chosen(index)` | `False` | Si l'élément est activé. |
| `toggle(index)` | rien | Ce que font Space, un clic ou la lettre de l'élément. |
| `mark_index(index)` | `1` s'il est choisi, sinon `0` | Laquelle des cinq marques il montre : `[ ]`, `[X]`, `[?]`, `( )`, `(•)`. |
| `mark_states(index)` | `{"checked": chosen}` | Les états selon lesquels la partie `::mark` est stylée. |
| `item_enabled(index)` | son bit de `enable_mask` | S'il peut être choisi. |

## Propriétés

| Propriété | Valeur par défaut | Ce que c'est |
|---|---|---|
| `items` | `[]` | Les légendes, chacune avec une `~lettre~` facultative. |
| `value` | `0` | Ce qui est choisi ; son sens appartient à la sous-classe (un bit par élément, un indice). |
| `sel` | `0` | L'élément sur lequel est le clavier. Le déplacer n'est pas choisir. |
| `enable_mask` | `-1` | Un bit par élément : un bit à zéro le grise. |
| `tooltips` | `[]` | Une par élément, en phase avec `items` ; `""` se rabat sur le `tooltip` du cluster. |
| `look` (style) | `auto` | Les marques : `auto` suit l'application, sinon un jeu désigné par son nom. |

Parties : `::item`, `::mark` et `::shortcut`, avec `:selected` (l'élément du clavier quand il a le focus) et
`:disabled`. Touches : Up/Down déplacent, Left/Right passent d'une colonne à l'autre, Home/End, Space bascule.

## Voir aussi

- [`Cluster` dans la référence de la bibliothèque](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) et [RadioButtons](radio-buttons.md), les deux de la bibliothèque
- [Control](control.md), sa classe de base
