<!-- source: c5da391243bf -->
# InputLine

Une ligne de texte modifiable avec un curseur : le `TInputLine` de Turbo Vision. Elle se trouve d'ordinaire dans une
boîte de dialogue, souvent à l'intérieur d'un [Field](field.md), qui ajoute une légende et un bouton d'historique.

![Une ligne de saisie dans une boîte de dialogue, contenant « readme.txt »](../../en/widgets/shots/input-line.svg)

## En balisage

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask for a new name.
RenameDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Rename"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~N~ew name"
        link: new_name

    InputLine:
        id: new_name
        x: 13
        y: 2
        anchors:
            right: 2
        max_length: 255
```

`value` est initialisée, jamais liée : le widget l'affecte à chaque frappe. Donnez un texte de départ depuis Python
(`dialog.new_name.value = "readme.txt"`) ou comme argument nommé du constructeur.

## En Python

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Rename", modal_width=40, modal_height=8)
    name = InputLine(parent=dialog, x=13, y=2, width=25, value="readme.txt", max_length=255)
    Label(parent=dialog, x=2, y=2, width=10, text="~N~ew name", link=name)
    return dialog
```

Relisez le texte depuis `accept()` ou après la réponse de la boîte de dialogue : `name.value`.

## Propriétés

| Propriété | Valeur par défaut | Ce que c'est |
|---|---|---|
| `value` | `""` | Le texte. Initialisé, jamais lié. |
| `max_length` | `0` | Le plus long texte qu'elle accepte ; `0` pour aucune limite. |
| `password` | `False` | Affiche chaque caractère comme `*` et n'en copie rien. |

## Touches

| Touche | Ce qu'elle fait |
|---|---|
| Left, Right, Home, End | Déplacent le curseur ; Ctrl+Left/Right par mots ; avec Shift, sélectionnent |
| Backspace, Delete | Suppriment un caractère, ou la sélection |
| Ctrl+Insert, Ctrl+C | Copient la sélection |
| Shift+Insert, Ctrl+V | Collent |
| Down | Déroule l'historique, quand la ligne en a un |

Un appui place le curseur sous le pointeur, un glisser sélectionne et un double clic sélectionne un mot.

## Voir aussi

- [`InputLine` dans la référence de la bibliothèque](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [Boîtes de dialogue et contrôles](../09-dialogs-and-controls.md)
