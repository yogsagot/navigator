<!-- source: 9c2100ae9b4a -->
# Tooltip

La boîte dans laquelle s'affiche le `tooltip` d'un widget : navkit en place une à côté du pointeur quand la souris s'est arrêtée sur un widget qui en a un, et la retire à la saisie suivante. Shift+F11 montre l'infobulle de l'endroit où se trouve le clavier, pour un terminal qui ne signale pas un pointeur au repos et pour qui ne prend pas la souris. Vous donnez le texte ; l'application fabrique la boîte.

![Une boîte de dialogue avec le focus sur sa deuxième case à cocher, dont l'infobulle s'affiche en dessous](../../en/widgets/shots/tooltip.svg)

## En balisage

`tooltip` est une propriété de tout widget : c'est donc une ligne, où que le widget soit déclaré :

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: Copy's options, each explained by a tooltip.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 9
    title: "Copy"
    buttons: "ok"

    CheckBoxes:
        x: 3
        y: 2
        width: 34
        height: 2
        items: ["~K~eep dates", "Copy ~a~ccess rights"]
        tooltips: ["The copy gets the original's times", "Owner, group and mode as the original's"]
        tooltip: "How the copies are made"
```

Un cluster prend une infobulle par élément (`tooltips`) ; un élément qui n'en a pas montre le `tooltip` du cluster lui-même. Un widget sans infobulle montre ce que dit l'ancêtre le plus proche qui en a une.

## En Python

<!-- shot: 60x11 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="ok", modal_width=40, modal_height=9)
    options = CheckBoxes(parent=dialog, x=3, y=2, width=34, height=2,
                         items=["~K~eep dates", "Copy ~a~ccess rights"])
    options.tooltips = ["The copy gets the original's times", "Owner, group and mode as the original's"]
    options.tooltip = "How the copies are made"
    return dialog
```

L'image, c'est Shift+F11 appuyé sur la deuxième case à cocher : `app.show_focus_tooltip()` fait de même depuis le code. Un widget qui dessine plusieurs choses répond selon l'endroit, en redéfinissant `tooltip_at(x, y)`, et indique où se trouve le clavier parmi elles avec `tooltip_anchor()` :

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## Touches dans une infobulle

Une chaîne ordinaire s'affiche telle quelle, tildes compris, si bien qu'un chemin n'a jamais besoin d'être échappé. Pour distinguer une touche dans la couleur `key` de l'infobulle, construisez le texte avec `with_keys`, qui en fait du `Markup` :

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## Propriétés

| Sur tout widget | Ce que c'est |
|---|---|
| `tooltip` | Ce que montre la souris arrêtée dessus ; `""` pour rien. |
| `tooltip_passes` | Si, n'en ayant pas à lui, il laisse ses ancêtres répondre. `False` sur la barre de défilement d'une liste. |
| `tooltip_at(x, y)` | L'infobulle en un point de ses propres coordonnées : `tooltip`, sauf redéfinition. |
| `tooltip_anchor()` | Où se trouve le clavier en lui, pour Shift+F11 : le curseur, sinon le coin. |

| Sur l'application | Ce que c'est |
|---|---|
| `tooltip_delay` | Les millisecondes pendant lesquelles le pointeur reste immobile avant que la boîte apparaisse. |
| `show_focus_tooltip()` | Montre maintenant l'infobulle du clavier ; `False` là où il n'y en a pas. |

Le widget `Tooltip` lui-même a `text` (une ligne par `\n`) et `anchor`, la cellule du pointeur. Il se place une cellule en dessous et à droite de l'ancre, ou à sa gauche ou au-dessus là où il dépasserait le bord, et renvoie à la ligne les lignes plus larges que l'écran. Sa partie `::key` colore les touches nommées dans du `Markup`.

## Voir aussi

- [`Tooltip` dans la référence de la bibliothèque](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md), une boîte qui s'en va d'elle-même
- [Widget](widget.md), où `tooltip` est déclaré
