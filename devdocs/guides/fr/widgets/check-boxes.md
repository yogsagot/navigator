<!-- source: ab11515117ab -->
# CheckBoxes

Une colonne de cases indépendantes, chacune cochée ou non : le `TCheckBoxes` de Turbo Vision. Sa `value` est un seul nombre, un bit par élément ; trois cases dont la première et la dernière sont cochées donnent donc `0b101`. C'est un [Cluster](cluster.md), comme [RadioButtons](radio-buttons.md).

![Trois cases à cocher dans une boîte de dialogue, la première et la dernière cochées, celle du milieu indéterminée](../../en/widgets/shots/check-boxes.svg)

## En balisage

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

Initialisez les coches depuis Python, sous forme de nombre : `dialog.options.value = 0b101`.

## En Python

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

Relisez-la par bit ou par légende :

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` affiche une case sous la forme `[?]`, ni cochée ni décochée : une seule boîte de dialogue pour plusieurs choses qui ne sont pas d'accord. Un tel bit vaut zéro dans `value`. Un appui la fait passer à cochée ; un bit présent dans `tristate` peut revenir à `[?]`.

## Propriétés

| Propriété | Valeur par défaut | Ce que c'est |
|---|---|---|
| `items` | `[]` | Les légendes, chacune avec une lettre `~A~` facultative. |
| `value` | `0` | Les cases cochées, le bit *i* pour l'élément *i*. |
| `mixed` | `0` | Les cases affichées `[?]`. |
| `tristate` | `0` | Les cases qu'un appui peut ramener à `[?]`. |
| `sel` | `0` | L'élément sur lequel se trouve le clavier ; le déplacer ne coche rien. |
| `enable_mask` | `-1` | Les éléments modifiables, un bit chacun ; un bit à zéro grise l'élément. |
| `tooltips` | `[]` | L'infobulle de chaque élément, dans le même ordre que `items`. |
| `checked` | | Les légendes cochées, sans leurs marques `~` (lecture seule). |

Les lignes au-delà de ce que `height` contient continuent dans une autre colonne. Les marques suivent l'option `--marks` de l'application (`[X]`, `[■]`...) ou la propriété de style `look`.

## Touches

| Touche | Ce qu'elle fait |
|---|---|
| Up, Down, Home, End | Se déplacer entre les éléments |
| Left, Right | La colonne suivante, quand il y en a plusieurs |
| Space | Cocher ou décocher l'élément |
| Alt+lettre, lettre | Cocher ou décocher l'élément dont la légende marque cette lettre |

Un clic coche l'élément sous le pointeur.

## Voir aussi

- [`CheckBoxes` dans la référence de la bibliothèque](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [Boîtes de dialogue et contrôles](../09-dialogs-and-controls.md)
