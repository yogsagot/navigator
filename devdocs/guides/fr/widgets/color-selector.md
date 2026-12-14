<!-- source: 54ae5f94b021 -->
# ColorSelector

Une grille de quatre sur quatre des seize couleurs du PC, dont une est choisie : le `TColorSelector` de Turbo Vision.
Son partenaire `ColorDisplay` montre un échantillon de texte dans les couleurs en cours de choix. *Options > Couleurs*
dans Navigator est construit avec eux.

![Un sélecteur de couleur de premier plan et un de fond, avec un échantillon de texte dans la paire choisie](../../en/widgets/shots/color-selector.svg)

## En balisage

`color` est un indice dans `COLORS`, les seize noms dans l'ordre de l'octet d'attribut. Un `ColorDisplay` lié à deux
sélecteurs les suit à mesure qu'ils changent :

```nml
from navkit.style import Style
from navkit.stylesheet import COLOR_NAMES
from navml.widgets.dialog.color_selector import COLORS, ColorDisplay, ColorSelector
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label

#: Pick a pair of colours.
ColoursDialog(Dialog):
    modal_width: 36
    modal_height: 14
    title: "Colours"

    Label:
        x: 2
        y: 2
        width: 12
        text: "~F~oreground"
        link: fore

    ColorSelector:
        id: fore
        x: 2
        y: 3
        width: 12
        height: 4
        color: 14

    Label:
        x: 18
        y: 2
        width: 12
        text: "~B~ackground"
        link: back

    ColorSelector:
        id: back
        x: 18
        y: 3
        width: 12
        height: 4
        color: 1

    ColorDisplay:
        x: 2
        y: 8
        width: 28
        height: 1
        sample: Style(fg=COLOR_NAMES[COLORS[max(0, fore.color)]], bg=COLOR_NAMES[COLORS[max(0, back.color)]])
```

## En Python

<!-- shot: 42x16 -->
```python
from navkit.reactive import bind
from navkit.style import Style
from navkit.stylesheet import COLOR_NAMES
from navml.widgets.dialog.color_selector import COLORS, ColorDisplay, ColorSelector
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Colours", modal_width=36, modal_height=14)
    fore = ColorSelector(parent=dialog, x=2, y=3, width=12, height=4, color=COLORS.index("yellow"))
    back = ColorSelector(parent=dialog, x=18, y=3, width=12, height=4, color=COLORS.index("blue"))
    Label(parent=dialog, x=2, y=2, width=12, text="~F~oreground", link=fore)
    Label(parent=dialog, x=18, y=2, width=12, text="~B~ackground", link=back)
    sample = ColorDisplay(parent=dialog, x=2, y=8, width=28, height=1)
    sample.sample = bind(lambda _: Style(fg=COLOR_NAMES[COLORS[max(0, fore.color)]],
                                          bg=COLOR_NAMES[COLORS[max(0, back.color)]]))
    return dialog
```

Un sélecteur fait douze colonnes (quatre cases de trois) sur quatre lignes. `choose(index)` est ce que fait une touche
ou un clic ; `color` vaut `-1` quand ce que tient l'appelant n'est aucune des seize, et alors aucune case n'est
marquée.

## Propriétés

| Widget | Propriété | Valeur par défaut | Ce que c'est |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | L'indice de la couleur choisie dans `COLORS`, ou `-1` pour aucune. |
| `ColorDisplay` | `sample` | `Style()` | Le style dans lequel l'échantillon est dessiné. |
| `ColorDisplay` | `text` | `" Text "` | Ce qui est affiché, répété sur toute la vue (traduit). |

Les couleurs sont dessinées par leur nom, si bien que `blue` est ce que le terminal, ou une palette épinglée, dessine
pour le bleu. Un `ColorDisplay` ne prend jamais le clavier.

## Touches

| Touche | Ce qu'elle fait |
|---|---|
| Left, Right | La couleur précédente ou suivante, en bouclant |
| Up, Down | Une ligne plus haut ou plus bas ; au-delà d'un bord, sur la colonne suivante, si bien qu'une touche maintenue parcourt toutes les couleurs |

Un clic choisit la case sous le pointeur ; le survol d'une case affiche le nom de la couleur.

## Voir aussi

- [`ColorSelector` dans la référence de la bibliothèque](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [Feuilles de style](../06-stylesheets.md)
