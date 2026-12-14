<!-- source: 1cf80c3f3072 -->
# Dialog

Une boîte modale encadrée et centrée, avec une rangée de boutons et une réponse : le `TDialog` de Turbo Vision. Tous
les autres contrôles de cette vitrine vivent d'ordinaire dans l'une d'elles. Une boîte de dialogue est un
[Modal](modal.md) doté de boutons.

![Une boîte de dialogue demandant s'il faut effacer un fichier, avec Yes et No](../../en/widgets/shots/dialog.svg)

## En balisage

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Ask before erasing a file.
EraseDialog(Dialog):
    modal_width: 44
    modal_height: 10
    title: "Erase"
    buttons: "yes-no"
    help_topic: "file-operations.md#erase"

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Erase readme.txt?"

    CheckBoxes:
        id: options
        x: 2
        y: 4
        height: 1
        anchors:
            right: 2
        items: ["~W~ipe the contents first"]
```

## En Python

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="Erase", buttons="yes-no", modal_width=44, modal_height=10)
    StaticText(parent=dialog, x=2, y=2, width=40, text="Erase readme.txt?")
    CheckBoxes(parent=dialog, x=2, y=4, width=40, height=1, items=["~W~ipe the contents first"])
    return dialog
```

## L'exécuter et lire sa réponse

`execute(app)` affiche la boîte de dialogue et répond quand elle se ferme. Un gestionnaire ne l'attend jamais : il
lance une tâche qui l'attend, sinon la boucle des trames se bloque.

```python
from navkit.widget import Widget
from navml.widgets.dialog.dialog import Dialog


class Files(Widget):
    async def on_erase(self, event) -> bool:
        self.spawn(self._erase())            # start it; do not await it here
        return True

    async def _erase(self) -> None:
        dialog = Dialog(title="Erase", prompt="Erase readme.txt?", buttons="yes-no")
        if await dialog.execute(self.application):
            ...                              # Yes
```

Ce qu'elle répond dépend de la rangée de boutons ; OK répond ce que renvoie `accept()` :

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## Propriétés

| Propriété | Valeur par défaut | Ce que c'est |
|---|---|---|
| `title` | `""` | La légende sur le bord supérieur. |
| `buttons` | `"ok-cancel"` | La rangée : `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` ou `none`. |
| `prompt` | `""` | Une ligne de texte au-dessus des boutons. |
| `modal_width`, `modal_height` | `50`, `10` | La taille qu'elle demande ; elle est centrée. |
| `first_focus` | `None` | Le contrôle où va le clavier en premier. |
| `help_topic` | `""` | Ce que F1 affiche tant que le clavier est ici. |
| `closable` | `True` | Si le coin `[■]` est dessiné et la ferme. |
| `close_on_outside_click` | `False` | Si un clic à l'extérieur l'annule, comme Esc. |
| `buttons_row` | la sienne | Les propres boutons de la boîte de dialogue, derniers dans l'ordre de tabulation ; listez les vôtres avec `buttons: "none"`. |

| Réponse | Rangée |
|---|---|
| `accept()` / `None` | OK / Annuler ou Esc |
| `True` / `False` / `None` | Oui / Non / Annuler ou Esc |

## Touches

| Touche | Ce qu'elle fait |
|---|---|
| Tab, Shift+Tab | Le contrôle suivant ou précédent ; les boutons de la boîte de dialogue viennent en dernier |
| Alt+lettre | Le contrôle dont la légende marque cette lettre avec `~` |
| Enter | Le bouton par défaut (OK, Oui) |
| Esc | Annuler : la boîte de dialogue répond `None` |

## Voir aussi

- [`Dialog` dans la référence de la bibliothèque](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [Boîtes de dialogue et contrôles](../09-dialogs-and-controls.md)
