<!-- source: ced21dbcbf18 -->
# ScrollBar

Une barre avec une flèche à chaque bout et un curseur de défilement qui montre où se trouve une vue dans quelque chose
de plus long qu'elle : le `TScrollBar` de Turbo Vision. C'est une commodité pour la souris, qui ne prend jamais le
clavier ; c'est la vue à côté qui a les touches. Un [ListViewer](list-viewer.md) en a déjà une ; cette page est pour
une vue à vous.

![Une barre de défilement verticale et une horizontale dans une boîte de dialogue](../../en/widgets/shots/scroll-bar.svg)

## En balisage

**Une barre de défilement émet au lieu de se déplacer elle-même.** Un clic, un glisser ou la molette lève un
`ScrollEvent` portant la valeur demandée ; le propriétaire décide, et déplace la barre (et sa vue) en affectant
`value` :

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.scroll_bar import ScrollBar

#: A page of a long text, and the bar beside it.
PageDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Page"

    ScrollBar:
        id: bar
        y: 1
        width: 1
        height: 7
        anchors:
            right: 1
        maximum: 100
        page: 10
        on_scroll: bar.value = event.value
```

Une `value` liée (`value: parent.top`) est la forme habituelle : le gestionnaire déplace alors ce à quoi elle est
liée.

## En Python

<!-- shot: 44x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.scroll_bar import ScrollBar, ScrollEvent


def example() -> Dialog:
    dialog = Dialog(title="Page", modal_width=40, modal_height=12)
    down = ScrollBar(parent=dialog, x=37, y=1, width=1, height=7, maximum=100, value=40, page=10)
    ScrollBar(parent=dialog, x=2, y=5, width=30, height=1, orientation="horizontal", maximum=100, value=75, page=10)

    async def scrolled(event: ScrollEvent) -> bool:
        down.value = event.value      # the owner decides; the bar does not move itself
        return True

    down.on_scroll = scrolled
    return dialog
```

`await bar.scroll_to(value)` demande la même chose depuis le code : il émet, et ne déplace rien.

## Propriétés

| Propriété | Valeur par défaut | Ce que c'est |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` ou `horizontal`. |
| `value` | `0` | Où commence la vue, de 0 à `maximum`. |
| `maximum` | `0` | La plus grande `value`. Zéro : rien à faire défiler, une piste pleine et pas de curseur de défilement. |
| `page` | `1` | De combien déplace un clic sur la piste, et la longueur dessinée du curseur de défilement. |
| `step` | `1` | De combien déplace un clic sur une flèche. |

| Propriété de style | Valeur par défaut | Ce que c'est |
|---|---|---|
| `chars` | ceux du terminal | Les caractères avec lesquels sont dessinés les flèches, la piste et le curseur de défilement. |

Ses parties sont `arrow` et `thumb`, pour qu'une feuille de style les colore autrement que la piste.

## Événements et souris

| Événement | Porte | Quand |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value` : où l'utilisateur a demandé d'aller | Un clic, un glisser du curseur de défilement, la molette |

- Un appui sur une flèche avance de `step`, sur la piste de `page`, et tous deux se répètent tant que le bouton reste
  enfoncé sur la partie appuyée.
- Un appui sur le curseur de défilement le fait glisser : la barre prend la souris jusqu'au relâchement.
- La molette déplace de trois pas par cran.

## Voir aussi

- [`ScrollBar` dans la référence de la bibliothèque](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [Événements, commandes et touches](../05-events-commands-keys.md)
