<!-- source: ea6e78e6edaf -->
# DropDown

La boîte qu'un bouton fait descendre sur une ligne d'une boîte de dialogue : encadrée, projetant une ombre, posée
sur la boîte de dialogue comme une fenêtre modale, et retirée par Esc, par un choix ou par un clic en dehors. Ce
n'est pas un widget que l'on place, mais la base que partagent les trois boîtes déroulantes de la bibliothèque --
[HistoryList](history-list.md) (une liste), le `Calendar` du [DateButton](date-button.md) (un mois) et le
`TimePicker` du [TimeButton](time-button.md) (un cadran d'horloge) -- et la base de la vôtre.

![Un champ de choix avec sa liste d'utilisateurs déroulée sur la boîte de dialogue](../../en/widgets/shots/drop-down.svg)

## En balisage

Une boîte déroulante n'est jamais déclarée : c'est le bouton qui la fait descendre qui l'est. Ici, le `▐↓▌` d'un
[ChoiceField](choice-field.md) fait descendre une `HistoryList` de ses `choices` :

```nml
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog

#: Give a file to another user.
OwnerDialog(Dialog):
    modal_width: 40
    modal_height: 11
    title: "Owner"

    ChoiceField:
        id: owner
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~O~wner"
        label_width: 8
        choices: ["root", "daemon", "www-data", "nobody", "backup"]
```

## En Python

<!-- shot: 46x13 -->
```python
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=40, modal_height=11)
    owner = ChoiceField(parent=dialog, x=2, y=2, width=36, label_text="~O~wner", label_width=8)
    owner.choices = ["root", "daemon", "www-data", "nobody", "backup"]
    owner.value = "www-data"
    dialog.owner = owner
    return dialog
```

`dialog.owner.entry.drop()` la fait descendre depuis le code, comme le fait une touche ou un clic sur la ligne.

## Votre propre boîte déroulante

Mélangez `DropDown` après la vue qu'elle est, placez-la avec `pin_rect` en coordonnées d'écran et confiez-la à
l'`overlay` de l'application. `close()` la retire :

```python
from navkit.widget import Widget
from navml.widgets.dialog.drop_down import DropDown
from navml.widgets.dialog.list_viewer import ListViewer


class ColourList(ListViewer, DropDown):
    """The sixteen colour names, dropped under a line; Enter puts one in it."""

    def __init__(self, line: Widget, **kwargs) -> None:
        super().__init__(**kwargs)
        self.line = line

    async def choose(self) -> bool:
        if self.selected is not None:
            self.line.value = self.selected
        self.close()
        return True


def drop_colours(line: Widget) -> None:
    box = ColourList(line, items=["black", "blue", "green", "cyan"])
    x, y = line.offset()
    box.pin_rect(x + line.x - 1, y + line.y + 1, line.width + 2, 6)
    line.application.overlay(box)
```

## Propriétés

| Propriété | Valeur par défaut | Ce que c'est |
|---|---|---|
| `close_on_outside_click` | `True` | Si un clic à l'extérieur la ferme, comme le fait Esc. |
| `shadow` | `True` | Projette l'ombre d'une fenêtre (un attribut de classe). |

Elle est modale dès le départ : le clavier y reste jusqu'à sa fermeture.

## Touches

| Touche | Ce qu'elle fait |
|---|---|
| Esc | La fermer sans rien choisir |
| Enter, double clic | Choisir (le `choose()` propre à la vue) |

Les touches propres à la vue passent en premier : une `HistoryList` se déplace avec les flèches et cherche au fil de
la frappe.

## Voir aussi

- [`DropDown` dans la référence de la bibliothèque](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md),
  [TimeButton](time-button.md)
- [Boîtes de dialogue et contrôles](../09-dialogs-and-controls.md)
