<!-- source: a743ccc0260b -->
# Modal

Une boîte fixe, centrée et encadrée qui retient toute saisie jusqu'à sa fermeture : le cadre, le titre et l'icône de
fermeture qu'a toute [Dialog](dialog.md), sans les boutons ni la réponse. Utilisez-la pour une boîte qui montre
quelque chose et que le code retire, comme un « veuillez patienter » ; utilisez une `Dialog` pour tout ce qui pose une
question.

![Une boîte modale indiquant qu'elle lit un répertoire](../../en/widgets/shots/modal.svg)

## En balisage

```nml
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText

#: Shown while a long read runs; taken down by code.
WaitBox(Modal):
    modal_width: 40
    modal_height: 6
    title: "Please wait"
    closable: False

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Reading /usr/share..."
```

La taille est liée à `modal_width` et `modal_height`, et la boîte est centrée : affectez ces deux-là, jamais `width`
et `height`, sinon la boîte est étirée sur tout l'écran quand elle est affichée.

## En Python

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

Une modale n'a pas d'`execute()` : affichez-la avec l'`overlay()` de l'application et retirez-la avec `close()`. Les
touches et les clics en dehors d'elle n'atteignent rien tant qu'elle est affichée, et le focus revient là où il était
quand elle se ferme.

```python
from navkit.widget import Widget
from navml.widgets.dialog.modal import Modal


class Reader(Widget):
    async def on_read(self, event) -> bool:
        self.wait = self.application.overlay(Modal(title="Please wait", modal_width=40, modal_height=6))
        self.spawn(self._read())
        return True

    async def _read(self) -> None:
        ...                      # the long work, on a thread
        self.wait.close()        # take the box down
```

## Propriétés

| Propriété | Valeur par défaut | Ce que c'est |
|---|---|---|
| `title` | `""` | Centré sur le bord supérieur, avec une espace de chaque côté. |
| `modal_width`, `modal_height` | `50`, `10` | La taille qu'elle demande ; elle est centrée. |
| `closable` | `True` | Si le coin `[■]` est dessiné et si un clic dessus ferme la boîte. |
| `first_focus` | `None` | Le contrôle où va d'abord le clavier, sinon le premier dans l'ordre de tabulation. |
| `help_topic` | `""` | Ce que montre F1 tant que le clavier est ici. |

Propriétés de style : `border` (`double` par défaut) et les parties `::title` et `::icon`. Une modale projette une
ombre.

## Touches

| Touche | Ce qu'elle fait |
|---|---|
| Alt+lettre | Active le contrôle dont la légende marque cette lettre avec `~` |

Tab et Esc sont ceux d'une [Dialog](dialog.md) ; une modale nue les laisse à ses contrôles.

## Voir aussi

- [`Modal` dans la référence de la bibliothèque](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [Boîtes de dialogue et contrôles](../09-dialogs-and-controls.md)
