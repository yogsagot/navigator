<!-- source: c7cb46934b2d -->
# Widget

La classe de base de navkit, celle de tout ce qui est à l'écran : un rectangle dans son parent, avec des enfants, un style tiré de la feuille de style, et un `render` qui le dessine. Un widget à vous est une sous-classe qui déclare son état sous forme de champs `reactive` et les dessine ; tout ce qui en change un le redessine.

![Trois indicateurs de niveau dessinés par un widget à part entière : CPU, Memory et Disk](../../en/widgets/shots/widget.svg)

## En balisage

Un document dont la racine n'a pas de base, `Name:`, dérive de `Widget`. Le balisage construit un widget à partir d'autres ; un widget qui se dessine lui-même le fait dans le `render` de sa moitié écrite à la main.

```nml
from navml.widgets.dialog.static_text import StaticText

#: A status line: a message on the left, the time on the right.
StatusLine:
    class default_height: 1

    #: What it says.
    property message: ""
    #: The time, as it is shown.
    property clock: "12:00"

    style:
        fg: black
        bg: cyan

    StaticText:
        x: 1
        width: max(0, parent.width - 8)
        height: 1
        text: root.message

    StaticText:
        x: max(0, parent.width - 6)
        width: 5
        height: 1
        text: root.clock
```

## En Python

<!-- shot: 32x3 -->
```python
from navkit.reactive import reactive
from navkit.screen import Surface
from navkit.widget import Widget


class Level(Widget):
    """A caption and how full something is, as a bar."""

    caption: str = reactive("")
    value: int = reactive(0)          # out of 100

    #: The filled part of the bar, for a sheet to colour apart.
    parts = ("bar",)
    #: One row, unless whoever places it says more.
    default_height = 1

    def render(self, surface: Surface) -> None:
        room = max(0, self.width - 14)
        filled = room * min(100, max(0, self.value)) // 100
        surface.fill(0, 0, self.width, self.height, " ", self.style)
        surface.draw_text(0, 0, self.caption, self.style, 8)
        surface.fill(8, 0, filled, 1, "█", self.part_style("bar"))
        surface.fill(8 + filled, 0, room - filled, 1, "·", self.style)
        surface.draw_text(self.width - 5, 0, f"{self.value:3d}%", self.style)


def example() -> Widget:
    board = Widget()
    for row, (caption, value) in enumerate((("CPU", 37), ("Memory", 64), ("Disk", 91))):
        level = Level(parent=board)
        level.caption, level.value = caption, value
        level.pin_rect(0, row, 32, 1)
    return board
```

Une sous-classe ordinaire de `Widget` ne prend que les mots-clés de la base (géométrie, `parent`, `inline_style`) : ses propres champs réactifs sont affectés après sa création. Un composant en balisage, ainsi qu'un [Control](control.md), prennent aussi les leurs comme mots-clés. Un `Widget` ordinaire dispose ses enfants dans sa propre taille, sauf si un côté est lié : `pin_rect` lie les quatre.

Une feuille met en forme la nouvelle classe par son nom, et ses parties après `::` :

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

Le texte se dessine avec `draw_text` ou `draw_runs`, jamais cellule par cellule, pour que l'hébreu et l'arabe sortent dans le bon ordre.

## Ce qu'utilise une sous-classe

| Nom | Ce que c'est |
|---|---|
| `x`, `y`, `width`, `height` | Sa place dans le parent. Liez-les (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`) pour les conserver. |
| `visible` | Si lui et ses enfants sont dessinés et atteints. |
| `can_focus` | S'il prend le clavier ; `focus()` le lui donne. |
| `tooltip` | Ce que montre la souris arrêtée dessus ; `tooltip_at(x, y)` pour un widget qui dessine plusieurs choses. |
| `inline_style`, `merge_style()` | Ses propres déclarations, par-dessus celles de la feuille. `style` est calculé à partir des deux. |
| `parts`, `part_style(name, **states)` | Les morceaux qu'il dessine avec un aspect propre, et l'aspect de chacun dans un état donné. |
| `default_height` | Sa hauteur quand aucune n'est donnée. |
| `render(surface)` | Le dessine, dans ses propres coordonnées. |
| `mounted()`, `unmounting()` | Quand il rejoint un arbre actif et quand il le quitte : les effets et les minuteurs démarrent et s'arrêtent ici. |
| `on_key`, `on_mouse_click`, `on_<event>` | Les gestionnaires, tous `async` ; `True` signifie traité. |
| `keys` | Une table de touches, `{"ctrl+s": Save}`. |
| `add(child)`, `remove(child)` | Ses enfants. |
| `emit(event)` | Envoie un événement à lui et à ses ancêtres. |

## Voir aussi

- [`Widget` dans la référence de la bibliothèque](../../../reference/navkit/widget.md#widget)
- [Control](control.md), la base de tout ce qui peut avoir le focus dans une boîte de dialogue
- [Les widgets depuis Python](../11-widgets-from-python.md) et [Feuilles de style](../06-stylesheets.md)
