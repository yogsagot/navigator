<!-- source: c05477d6bb32 -->
# Button

Une boîte sur laquelle on appuie, avec une légende centrée et une ombre en demi-blocs : le `TButton` de Turbo Vision tel
que DOS Navigator le dessine. `►` et `◄` marquent le bouton sur lequel Enter appuierait. Pressé, il demande sa
`command`, ou émet un clic.

![Une boîte de dialogue avec un bouton Browse à côté d'un champ, au-dessus de OK et Cancel](../../en/widgets/shots/button.svg)

## En balisage

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Pick a directory to copy into.
TargetDialog(Dialog):
    modal_width: 50
    modal_height: 10
    title: "Copy"

    Field:
        id: target
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~T~o"
        label_width: 4

    Button:
        id: browse
        x: 2
        y: 4
        width: 14
        height: 2
        text: "~B~rowse..."
        on_click: root.close("browse")
```

Un bouton fait deux lignes de haut (sa face et son ombre) et une colonne de plus que sa face. `on_click:` est un
gestionnaire d'une ligne ; sans cette ligne, un clic sur un enfant doté d'un `id` atteint la moitié Python sous la
forme `on_<id>_click` :

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## En Python

<!-- shot: 56x12 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=50, modal_height=10)
    target = Field(parent=dialog, x=2, y=2, width=46, label_text="~T~o", label_width=4)
    target.value = "/srv/backup/"
    Button("~B~rowse...", parent=dialog, x=2, y=4, width=14, height=2)
    return dialog
```

Un bouton qui exécute une commande au lieu d'émettre un clic la reçoit par `command=` : une classe ou une instance de
commande, demandée comme une touche ou une entrée de menu la demanderait.

## Propriétés

| Propriété | Valeur par défaut | Ce que c'est |
|---|---|---|
| `text` | `""` | La légende, avec une séquence `~A~` qui marque la lettre qui l'actionne. |
| `default` | `False` | Si Enter actionne ce bouton depuis n'importe où dans la boîte de dialogue. Un seul par boîte. |
| `command` | `None` | Une classe ou une instance de commande à demander quand il est pressé ; `None` émet un clic à la place. |
| `flat` | `False` | Dessiné sans ombre, la face remplissant le rectangle : un petit bouton d'une ligne à côté d'une ligne de saisie. |
| `down` | `False` | S'il est dessiné enfoncé : maintenu sous la souris ou sous Space. |

## Événements et touches

| Événement | Quand |
|---|---|
| `ClickEvent` (`on_click`) | Pressé par Enter, Space, son Alt+lettre ou un clic, et il n'a pas de `command` |

| Touche | Ce qu'elle fait |
|---|---|
| Enter, Space | L'actionner ; avec Space, le clic vient au relâchement |
| Alt+lettre | Prendre le clavier et l'actionner, depuis n'importe où dans la boîte de dialogue |
| Left, Up, Right, Down | Le clavier passe au bouton voisin de la rangée |

Un clic arrive quand le bouton de la souris est relâché au-dessus de lui. Son infobulle nomme les touches qui
l'actionnent.

## Voir aussi

- [`Button` dans la référence de la bibliothèque](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [Boîtes de dialogue et contrôles](../09-dialogs-and-controls.md), [Événements, commandes et touches](../05-events-commands-keys.md)
