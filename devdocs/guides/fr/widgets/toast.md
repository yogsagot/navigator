<!-- source: 4c2eabd8dc21 -->
# Toast

Un mot en passant : une petite boîte encadrée qui dit que quelque chose est arrivé, qu'une copie en arrière-plan est terminée, et qui s'en va d'elle-même au bout de quelques secondes ou sur un clic. Elle ne prend jamais le clavier et n'attend aucune réponse ; pour cela, utilisez un [Dialog](dialog.md).

![Un toast intitulé Copy disant 12 files copied, en bas à droite de l'écran](../../en/widgets/shots/toast.svg)

## En balisage

Un toast est créé quand quelque chose arrive : on l'affiche donc depuis un gestionnaire plutôt que de le déclarer. Une fenêtre peut tout de même lui donner une place à elle :

```nml
from navml.widgets.toast import Toast

#: A board with a toast pinned to its bottom right, shown while there is news.
Board:
    #: The last thing that happened; "" for nothing.
    property news: ""

    Toast:
        id: note
        visible: root.news != ""
        text: root.news
        title: "News"
        seconds: 0.0
        width: self.natural_width
        height: 3
        x: max(0, parent.width - self.width - 1)
        y: max(0, parent.height - 3)
```

`seconds: 0.0` garde un toast déclaré pour de bon. Un toast parti de lui-même serait retiré de l'arbre, et le balisage n'aurait plus rien à montrer la fois suivante.

## En Python

<!-- shot: 44x8 -->
```python
from navkit.reactive import bind
from navml.widgets.toast import Toast


def example() -> Toast:
    toast = Toast("12 files copied", title="Copy", seconds=0.0)  # 0: stays up, for the picture
    toast.height = bind(lambda t: 3)            # bound: the root sizes what it holds unless told
    toast.width = bind(lambda t: t.natural_width)
    toast.x = bind(lambda t: max(0, t.parent.width - t.width - 1) if t.parent else 0)
    toast.y = bind(lambda t: max(0, t.parent.height - t.height) if t.parent else 0)
    return toast
```

Ajoutez-le au widget au-dessus duquel il s'affiche, d'ordinaire la racine : `app.root.add(toast)`. Sa hauteur et sa largeur sont liées, non affectées, sinon la disposition de la racine le rend aussi grand que l'écran ; liez aussi `x` et `y` pour le garder dans un coin lors d'un redimensionnement. Il compte ses `seconds` à partir du moment où il est monté, et se retire quand elles sont écoulées ou qu'on clique dessus ; donnez à `gone` un appelable pour en être averti, afin de resserrer une pile de toasts :

```python
from navkit.reactive import bind
from navml.widgets.toast import Toast


def show(root, text):
    toast = Toast(text, title="Done")                # five seconds, then gone
    toast.height = bind(lambda t: 3)
    toast.width = bind(lambda t: t.natural_width)
    toast.x, toast.y = 1, 1
    toast.gone = lambda t: print("gone:", t.text)
    return root.add(toast)
```

`dismiss()` en retire un tout de suite.

## Propriétés

| Propriété | Valeur par défaut | Ce que c'est |
|---|---|---|
| `text` | `""` | Ce qu'il dit, sur une ligne. |
| `title` | `""` | Sur le bord supérieur, comme le titre d'une fenêtre. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | Combien de temps il reste affiché ; `0.0` ou moins pour jusqu'au clic. Un flottant : `seconds=0` est refusé. |
| `natural_width` | calculée | La largeur qu'il aimerait avoir : le texte avec une espace et le cadre de chaque côté, ou la place du titre. |
| `gone` | `None` | Appelé avec le toast une fois qu'il est parti. |

Sa hauteur est de 3 lignes. Un clic gauche dessus le fait disparaître. Ses couleurs sont celles de la règle `Toast` de la feuille de style, celles de l'infobulle dans les thèmes de Navigator.

## Voir aussi

- [`Toast` dans la référence de la bibliothèque](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md), l'autre boîte qui vient et s'en va d'elle-même
- [Dialog](dialog.md) pour un message qui attend une réponse
