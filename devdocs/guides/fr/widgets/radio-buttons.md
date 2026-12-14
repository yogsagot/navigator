<!-- source: 6d035ea79436 -->
# RadioButtons

Une colonne de choix dont exactement un est retenu : le `TRadioButtons` de Turbo Vision. Sa `value` est l'indice de
celui qui est retenu. Un [Cluster](cluster.md), comme le sont les [CheckBoxes](check-boxes.md).

![Trois boutons radio dans une boîte de dialogue, le deuxième retenu](../../en/widgets/shots/radio-buttons.svg)

## En balisage

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

#: How to sort.
SortDialog(Dialog):
    modal_width: 36
    modal_height: 10
    title: "Sort"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~S~ort by"
        link: order

    RadioButtons:
        id: order
        x: 13
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["~N~ame", "Si~z~e", "~D~ate"]
```

## En Python

<!-- shot: 42x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons


def example() -> Dialog:
    dialog = Dialog(title="Sort", modal_width=36, modal_height=10)
    order = RadioButtons(parent=dialog, x=13, y=2, width=21, height=3,
                         items=["~N~ame", "Si~z~e", "~D~ate"], value=1)
    Label(parent=dialog, x=2, y=2, width=10, text="~S~ort by", link=order)
    return dialog
```

Lisez la réponse comme un indice ou comme sa légende :

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## Propriétés

| Propriété | Valeur par défaut | Ce que c'est |
|---|---|---|
| `items` | `[]` | Les légendes, chacune avec une lettre `~A~` facultative. |
| `value` | `0` | L'indice de l'élément retenu. |
| `sel` | `0` | L'élément sur lequel se trouve le clavier ; ici, le déplacer retient aussi l'élément. |
| `enable_mask` | `-1` | Les éléments qui peuvent être retenus, un bit chacun ; un bit à zéro grise l'élément. |
| `tooltips` | `[]` | L'infobulle de chaque élément, en correspondance avec `items`. |
| `choice` | | La légende retenue, sans sa marque `~` (en lecture seule). |

Les lignes au-delà de ce que `height` contient continuent dans une autre colonne.

## Touches

| Touche | Ce qu'elle fait |
|---|---|
| Up, Down, Home, End | Se déplacer, et retenir l'élément atteint |
| Left, Right | La colonne suivante, quand il y en a plusieurs |
| Space | Retenir l'élément |
| Alt+lettre, lettre | Retenir l'élément dont la légende la marque |

Un clic retient l'élément sous le pointeur.

## Voir aussi

- [`RadioButtons` dans la référence de la bibliothèque](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [Boîtes de dialogue et contrôles](../09-dialogs-and-controls.md)
