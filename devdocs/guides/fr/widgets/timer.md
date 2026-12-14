<!-- source: 2693d2f09389 -->
# Timer

Un widget invisible qui émet un `TimerEvent` toutes les `interval` millisecondes, que ce qui le contient traite par
`on_timer`. Il ne dessine rien et ne prend pas de place : placez-le dans un arbre et il bat tant qu'il est monté.

![Une boîte de dialogue disant qu'elle se ferme dans 10 secondes, son texte tenu à jour par un minuteur](../../en/widgets/shots/timer.svg)

## En balisage

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.timer import Timer

#: Says it is closing, and counts down to it.
ClosingSoon(Dialog):
    modal_width: 36
    modal_height: 8
    title: "Update"
    buttons: "ok"

    #: Seconds before it goes.
    property left: 10

    StaticText:
        y: 2
        anchors:
            left: 2
            right: 2
        align: "center"
        text: "Closing in %d seconds" % root.left

    Timer:
        interval: 1000
        on_timer: root.left = max(0, root.left - 1)
```

Le minuteur change une propriété, et le texte qui lui est lié suit. Une ligne `on_timer:` dans le balisage est une
instruction exécutée à chaque battement ; pour désigner plutôt une méthode, donnez un `id` au minuteur et écrivez
`on_<id>_timer` dans la moitié écrite à la main.

## En Python

<!-- shot: 42x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.timer import Timer


class ClosingSoon(Dialog):
    def __init__(self, seconds: int = 10, **kwargs):
        super().__init__(title="Update", buttons="ok", modal_width=36, modal_height=8, **kwargs)
        self.left = seconds
        self.line = StaticText(parent=self, x=2, y=2, width=32, align="center")
        self.timer = Timer(parent=self)
        self.show()

    def show(self) -> None:
        self.line.text = f"Closing in {self.left} seconds"

    async def on_timer(self, event) -> bool:
        self.left = max(0, self.left - 1)
        self.show()
        return True


def example() -> ClosingSoon:
    return ClosingSoon()
```

Un `TimerEvent` part du minuteur vers l'extérieur comme tout événement émis, si bien que le widget le plus proche doté
de `on_timer` le reçoit ; renvoyez `True` pour dire qu'il est traité. Un battement est livré par la file d'événements,
si bien que le gestionnaire s'exécute dans un lot comme celui d'une touche, et ce qu'il change est dessiné à la trame
suivante.

## Propriétés

| Propriété | Valeur par défaut | Ce que c'est |
|---|---|---|
| `interval` | `1000` | Les millisecondes entre deux événements. `0` ou moins l'arrête ; un changement relance le décompte. |

| Événement | Gestionnaire | Contenu |
|---|---|---|
| `TimerEvent` | `on_timer` | Rien. |

Il ne compte que tant qu'il est monté : depuis le moment où il rejoint un arbre vivant, ou depuis le démarrage de
l'application pour un arbre monté avant, jusqu'à ce qu'il soit retiré. Le remettre en place relance un décompte neuf.
Son horloge est le `call_every` de l'application ; utilisez-le directement pour une répétition qui n'a pas besoin de
widget.

## Voir aussi

- [`Timer` dans la référence de la bibliothèque](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md), qui tourne sur la même horloge
- [Événements, commandes et touches](../05-events-commands-keys.md) pour la façon dont voyage un événement émis
