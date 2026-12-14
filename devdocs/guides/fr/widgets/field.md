<!-- source: 42c4982f6bf9 -->
# Field

Une légende et la ligne qu'elle nomme, côte à côte, avec un bouton `▐↓▌` facultatif qui déroule les lignes saisies
auparavant : un [Label](label.md), une [InputLine](input-line.md) et un bouton [History](history-list.md) sur une
rangée. La manière dont la plupart des boîtes de dialogue demandent une ligne de texte.

![Deux champs dans une boîte de dialogue, le premier avec un bouton d'historique](../../en/widgets/shots/field.svg)

## En balisage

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

Un champ fait une ligne de haut ; n'écrivez pas `height: 1`. Les lignes saisies dans les champs d'un même
`history_id` sont proposées par tous ; OK enregistre la ligne, Annuler non.

## En Python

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

`value` atteint la ligne intérieure (`field.entry.value`) dans les deux sens ; lisez-la depuis `accept()`.

## Propriétés

| Propriété | Valeur par défaut | Ce que c'est |
|---|---|---|
| `value` | `""` | Le texte de la ligne (un alias de `entry.value`). |
| `label_text` | `""` | La légende, avec une séquence `~A~`. |
| `label_width` | `12` | Les colonnes qu'occupe la légende avant le début de la ligne. |
| `history_id` | `""` | L'historique dans lequel la ligne mémorise ; en nommer un affiche le bouton `▐↓▌`, qui prend trois colonnes. |
| `choices` | `[]` | Une liste fixe que le bouton déroule à la place d'un historique. |
| `key` | `""` | Ce que le champ modifie, par son nom, pour une page qui initialise et recueille ses champs. |

Ses parties ont des ids : `caption` (le `Label`), `entry` (l'`InputLine`) et `history` (le bouton).

## Touches

| Touche | Ce qu'elle fait |
|---|---|
| Alt+lettre | Met le clavier dans la ligne, la lettre étant celle que marque la légende |
| Down | Déroule l'historique ou les choix |

Toutes les autres touches sont celles de l'[InputLine](input-line.md).

## Voir aussi

- [`Field` dans la référence de la bibliothèque](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [Boîtes de dialogue et contrôles](../09-dialogs-and-controls.md)
