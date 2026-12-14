<!-- source: ff1567019586 -->
# ChoiceLine

Une ligne dans laquelle on choisit, où l'on ne tape jamais : son texte ne peut venir que d'une liste fixe, que déroule le bouton `▐↓▌` placé à côté. Elle a l'aspect d'une [InputLine](input-line.md) et prend le focus comme elle, si bien qu'aucune faute de frappe n'est possible. La plupart des boîtes de dialogue l'utilisent au travers de [ChoiceField](choice-field.md), qui ajoute la légende et le bouton.

![Une ligne de choix contenant « root », avec son bouton de liste déroulante](../../en/widgets/shots/choice-line.svg)

## En balisage

La liste appartient au bouton, un `History` doté de `choices` et lié à la ligne :

```nml
from navml.widgets.dialog.choice_line import ChoiceLine
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.label import Label

#: Give a file to another user.
OwnerDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Owner"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~O~wner"
        link: owner

    ChoiceLine:
        id: owner
        x: 11
        y: 2
        width: 24

    History:
        x: 35
        y: 2
        width: 3
        height: 1
        link: owner
        choices: ["root", "daemon", "www-data", "nobody"]
```

## En Python

<!-- shot: 46x10 -->
```python
from navml.widgets.dialog.choice_line import ChoiceLine
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=40, modal_height=8)
    owner = ChoiceLine(parent=dialog, x=11, y=2, width=24, value="root")
    History(parent=dialog, x=35, y=2, width=3, height=1, link=owner,
            choices=["root", "daemon", "www-data", "nobody"])
    Label(parent=dialog, x=2, y=2, width=8, text="~O~wner", link=owner)
    return dialog
```

`owner.drop()` déroule la liste depuis le code ; `owner.value` est le choix.

## Propriétés

`ChoiceLine` n'ajoute aucune propriété à celles d'[InputLine](input-line.md) : `value` est le texte, l'un des `choices` du bouton ou la valeur initiale qu'on lui a donnée. La liste est constituée des `choices` du `History` lié.

## Touches

| Touche | Ce qu'elle fait |
|---|---|
| Toute touche sauf celles ci-dessous, Enter compris | Dérouler la liste ; une touche imprimable lance aussi sa recherche, si bien que `ro` arrive sur `root` |
| Tab, Shift+Tab, Esc, Alt+lettre | Laissées à la boîte de dialogue |
| Up, Down | Laissées à la boîte de dialogue |

Un clic déroule aussi la liste ; un collage est refusé. Dans la liste déroulée, Enter ou un double-clic prend l'entrée, et Esc laisse la ligne telle qu'elle était.

## Voir aussi

- [`ChoiceLine` dans la référence de la bibliothèque](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [Boîtes de dialogue et contrôles](../09-dialogs-and-controls.md)
