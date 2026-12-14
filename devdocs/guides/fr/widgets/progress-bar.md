<!-- source: 78e589ee2582 -->
# ProgressBar

Une barre qui se remplit à mesure que le travail avance : `value` sur `total`, dessinée avec les caractères de jauge de DOS Navigator, `█` pour la partie faite et `▒` pour le reste. Elle est aussi longue que le dit celui qui la place ; le pourcentage ou un compte à côté, c'est à vous de l'écrire.

![Une boîte de dialogue copiant des fichiers, sa barre remplie aux deux cinquièmes et 40% en dessous](../../en/widgets/shots/progress-bar.svg)

## En balisage

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.progress_bar import ProgressBar

#: How far a copy has got.
CopyProgress(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Copying"
    buttons: "none"

    #: Bytes copied so far, and how many there are.
    property done: 0
    property size: 0

    StaticText:
        y: 2
        anchors:
            left: 2
            right: 2
        text: "readme.txt"

    ProgressBar:
        id: bar
        y: 4
        anchors:
            left: 2
            right: 2
        value: root.done
        total: root.size

    StaticText:
        y: 5
        anchors:
            left: 2
            right: 2
        align: "center"
        text: "%d%%" % bar.percent
```

Liez `value` et `total` à ce qui compte le travail ; la barre se redessine dès que l'une des deux change.

## En Python

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.progress_bar import ProgressBar


def example() -> Dialog:
    dialog = Dialog(title="Copying", buttons="none", modal_width=40, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=36, text="readme.txt")
    bar = ProgressBar(parent=dialog, x=2, y=4, width=36)
    bar.total = 2_000_000                     # its own values are assigned, not passed
    bar.value = 800_000                       # from the worker's progress, as it goes
    StaticText(parent=dialog, x=2, y=5, width=36, align="center", text=f"{bar.percent}%")
    return dialog
```

Un travail fait dans un thread rend compte dans des champs ordinaires ; copiez-les dans `value` sur la boucle (un minuteur, ou un événement posté), jamais depuis le thread lui-même.

## Propriétés

| Propriété | Valeur par défaut | Ce que c'est |
|---|---|---|
| `value` | `0` | Où en est le travail. |
| `total` | `0` | Jusqu'où il va. `0` ou moins est un travail vide, affiché comme terminé. |
| `fraction` | calculée | La part faite, de 0 à 1. |
| `percent` | calculée | Le pourcentage entier, arrondi vers le bas : 100 seulement une fois terminé. |

| Propriété de style | Valeur par défaut | Ce que c'est |
|---|---|---|
| `chars` | `dos` | Les caractères : `dos` (`█▒`) ou `ascii` (`#.`). |
| `::done` part | le style du widget | La partie faite, pour qu'une feuille la colore à part du reste. |

Sa hauteur est d'une ligne par défaut. Sans `tooltip` à elle, laisser la souris dessus montre exactement combien est fait, sur combien, et ce qui reste.

## Voir aussi

- [`ProgressBar` dans la référence de la bibliothèque](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- [Spinner](spinner.md) pour un travail dont on ne peut pas prévoir la fin
- [La boucle d'événements](../02-event-loop.md) pour rendre compte depuis un thread
