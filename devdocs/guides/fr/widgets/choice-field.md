<!-- source: 5cc31465d886 -->
# ChoiceField

Une légende, une [ChoiceLine](choice-line.md) et le bouton `▐↓▌` qui déroule ses choix, sur une seule ligne : un
[Field](field.md) dont la valeur ne peut être qu'un élément d'une liste fixe. Du balisage seul, une `HorizontalLayout`
de trois widgets.

![Deux champs de choix dans une boîte de dialogue, propriétaire « root » et groupe « staff »](../../en/widgets/shots/choice-field.svg)

## En balisage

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

## En Python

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

`value` et `choices` sont des alias de ceux de la ligne et du bouton, si bien qu'un appelant n'a jamais à fouiller à
l'intérieur : `dialog.owner.value`. Un alias n'atteint sa cible qu'une fois que le champ a construit ses enfants ;
affectez-les donc après la construction, et non comme arguments nommés du constructeur.

## Propriétés

| Propriété | Valeur par défaut | Ce que c'est |
|---|---|---|
| `label_text` | `""` | La légende, avec une lettre `~A~` qui donne le focus à la ligne. |
| `label_width` | `12` | Les colonnes que prend la légende avant la ligne. |
| `value` | `""` | Le texte de la ligne : un des `choices`, ou la valeur initiale qu'on lui a donnée. |
| `choices` | `[]` | Ce que le bouton déroule. |
| `key` | `""` | Ce qu'il édite, par nom, pour une page qui initialise et relit ses champs. |

Il fait une ligne de haut ; n'écrivez pas `height: 1` dessous. Les enfants sont `caption`, `entry` et `history`.

## Touches

Celles de [ChoiceLine](choice-line.md) : toute touche sauf Tab, Shift+Tab, Esc, Up, Down et Alt+lettre déroule la
liste, une touche imprimable y lançant une recherche. Alt et la lettre de la légende mettent le clavier dans la ligne.

## Voir aussi

- [`ChoiceField` dans la référence de la bibliothèque](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [Boîtes de dialogue et contrôles](../09-dialogs-and-controls.md)
