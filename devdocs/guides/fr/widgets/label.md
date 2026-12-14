<!-- source: b17231b80132 -->
# Label

Une légende qui appartient au contrôle placé à côté de lui : le `TLabel` de Turbo Vision. Sa lettre marquée, ou un clic
sur elle, met le clavier dans le contrôle que désigne son `link`, et elle s'allume tant que ce contrôle a le clavier.

![Deux légendes à côté de deux lignes de saisie dans une boîte de dialogue](../../en/widgets/shots/label.svg)

## En balisage

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask for a user and a host.
LoginDialog(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Log in"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~U~ser"
        link: user

    InputLine:
        id: user
        x: 11
        y: 2
        anchors:
            right: 2

    Label:
        x: 2
        y: 4
        width: 8
        text: "~H~ost"
        link: host

    InputLine:
        id: host
        x: 11
        y: 4
        anchors:
            right: 2
```

`link` prend un `id` du même document. Une légende et sa ligne côte à côte, c'est assez courant pour avoir son propre
widget : [Field](field.md).

## En Python

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Log in", modal_width=40, modal_height=10)
    user = InputLine(parent=dialog, x=11, y=2, width=27, value="juris")
    host = InputLine(parent=dialog, x=11, y=4, width=27)
    Label(parent=dialog, x=2, y=2, width=8, text="~U~ser", link=user)
    Label(parent=dialog, x=2, y=4, width=8, text="~H~ost", link=host)
    return dialog
```

## Propriétés

| Propriété | Valeur par défaut | Ce que c'est |
|---|---|---|
| `text` | `""` | La légende, avec une séquence `~A~` qui marque la lettre qui l'atteint. |
| `align` | `"left"` | `left`, `center` ou `right`. |
| `link` | `None` | Le contrôle auquel appartient cette légende ; en balisage, un `id` du même document. |

## Touches

| Touche | Ce qu'elle fait |
|---|---|
| Alt+lettre | Met le clavier dans le contrôle lié, la lettre étant celle que marque `~` |

Un clic sur la légende fait de même. La légende elle-même ne prend jamais le clavier.

## Voir aussi

- [`Label` dans la référence de la bibliothèque](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [Boîtes de dialogue et contrôles](../09-dialogs-and-controls.md)
