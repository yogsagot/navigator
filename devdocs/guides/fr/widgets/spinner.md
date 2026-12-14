<!-- source: b45439e2b546 -->
# Spinner

Une cellule qui tourne pendant qu'un travail se poursuit : pour un travail dont on ne peut pas prévoir la fin, afin
qu'une boîte qui dit *Reading file* ne ressemble pas à un programme bloqué. Il avance tout seul, toutes les `interval`
millisecondes, tant qu'il est à l'écran.

![Une boîte qui lit un fichier, un spinner tournant à côté de son message](../../en/widgets/shots/spinner.svg)

## En balisage

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.spinner import Spinner

#: Work of unknown length.
ReadingBox(Dialog):
    modal_width: 34
    modal_height: 5
    title: ""
    buttons: "none"

    Spinner:
        id: spinner
        x: 9
        y: 2
        width: 1
        height: 1

    StaticText:
        x: 11
        y: 2
        width: 20
        text: "Reading file"
```

## En Python

<!-- shot: 40x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.spinner import Spinner


def example() -> Dialog:
    dialog = Dialog(title="", buttons="none", modal_width=34, modal_height=5)
    Spinner(parent=dialog, x=9, y=2, width=1, height=1)
    StaticText(parent=dialog, x=11, y=2, width=20, text="Reading file")
    return dialog
```

Il commence à tourner quand il est monté et s'arrête quand il est retiré : rien à démarrer ni à arrêter à la main.
Mettez `interval` à `0` pour l'immobiliser, ou masquez-le (`visible`) une fois le travail terminé.

## Propriétés

| Propriété | Valeur par défaut | Ce que c'est |
|---|---|---|
| `interval` | `100` | Les millisecondes entre deux trames ; `0` ou moins l'immobilise. |
| `frame` | `0` | La trame affichée ; elle compte indéfiniment, la cellule l'affiche modulo la longueur du jeu. |

| Propriété de style | Valeur par défaut | Ce que c'est |
|---|---|---|
| `frames` | `auto` | Les caractères qu'il fait défiler : `auto` et `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) ou `ascii`. |

Ses propres valeurs s'affectent après la construction (`spinner.interval = 0`), et ne se passent pas comme
mots-clés.

## Voir aussi

- [`Spinner` dans la référence de la bibliothèque](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md) pour un travail dont la durée est connue
- [Timer](timer.md), qui tourne sur la même horloge
