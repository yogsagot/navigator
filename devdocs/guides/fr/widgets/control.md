<!-- source: bb334b16b18d -->
# Control

La base de tout ce dans quoi une boîte de dialogue peut placer le clavier : la vue focalisable de Turbo Vision. Un
`Control` est un [Widget](widget.md) qui prend le focus sauf s'il est désactivé, répond à sa lettre `~X~` et reçoit
ses propriétés déclarées comme mots-clés du constructeur. Dérivez-en une sous-classe pour un contrôle que la
bibliothèque n'a pas.

![Une boîte de dialogue avec un sélecteur de quantité, bâti sur Control, et un bouton OK](../../en/widgets/shots/control.svg)

## En balisage

La moitié en balisage d'un contrôle déclare ce qu'il contient ; la façon dont il se dessine et ce que font les
touches relèvent de la moitié écrite à la main (`stepper.py` à côté de `stepper.nml`) :

```nml
from navml.widgets.dialog.control import Control

#: A number changed with the arrows, between two bounds.
Stepper(Control):
    class default_height: 1

    #: The caption, with its ~letter~.
    property text: ""
    property value: 1
    property minimum: 0
    property maximum: 99
```

Placé dans une boîte de dialogue, il est comme n'importe quel contrôle : `Stepper:` avec `text: "~Q~uantity"`,
`value: 3`, et l'ordre de tabulation de la boîte de dialogue, sa lettre et `disabled` fonctionnent d'emblée.

## En Python

<!-- shot: 40x10 -->
```python
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.screen import Surface
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.control import Control
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import draw_caption


class Stepper(Control):
    """A number changed with the arrows, between two bounds."""

    text: str = reactive("")
    value: int = reactive(1)
    minimum: int = reactive(0)
    maximum: int = reactive(99)

    parts = ("shortcut", "value")
    default_height = 1

    def render(self, surface: Surface) -> None:
        surface.fill(0, 0, self.width, self.height, " ", self.style)
        used = draw_caption(surface, 0, 0, self.text, self.style, self.part_style("shortcut"))
        surface.draw_text(used + 1, 0, f" ◄ {self.value:>2} ► ", self.part_style("value"))

    async def on_key(self, event: KeyEvent) -> bool:
        if self.inert:
            return False
        if event.key in ("left", "-"):
            self.value = max(self.minimum, self.value - 1)
        elif event.key in ("right", "plus"):
            self.value = min(self.maximum, self.value + 1)
        else:
            return False
        return True


def example() -> Dialog:
    dialog = Dialog(title="Order", buttons="none", modal_width=34, modal_height=8)
    Stepper(parent=dialog, x=3, y=2, width=24, text="~Q~uantity", value=3, maximum=10)
    Button("~O~K", parent=dialog, x=11, y=4, width=10, height=2, default=True)
    return dialog
```

C'est `take_declared` qui permet à `Stepper(value=3)` de fonctionner : chaque valeur réactive que la classe déclare
est un mot-clé. Le premier contrôle de la boîte de dialogue prend le clavier, si bien que l'image montre le sélecteur
avec le focus.

Une feuille de style le met en forme par son nom de classe, ses parties et ses états (les variables propres au thème
le gardent dans l'aspect de la boîte de dialogue) :

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## Ce qu'il ajoute à Widget

| Nom | Ce que c'est |
|---|---|
| `accepts_focus` | Attribut de classe : s'il prendrait le clavier une fois activé. `False` pour un [Label](label.md). |
| `disabled` | Le retire de l'ordre de tabulation et le grise ; `inert` est vrai tant que lui ou un ancêtre est désactivé. |
| `can_focus` | Lié à `accepts_focus and not inert` : lisez-le, ne l'affectez pas. |
| `key` | Ce qu'il modifie, par son nom, pour une page qui initialise et recueille ses contrôles par ce nom. |
| `shortcut` | Valeur calculée : la `~letter~` de son `text`, en minuscule, ou `""`. |
| `shortcut_match(letter)` | Si la lettre l'atteint en ce moment. |
| `activate(letter)` | Ce que fait la lettre : donner le focus, sauf si une sous-classe en dit davantage (un bouton s'enfonce). |
| `on_mouse_click` | Donne le focus sur un appui du bouton gauche et ne revendique rien : appelez-le en premier depuis une surcharge. |

`parse_shortcut("~O~K")` donne `("OK", 0, "o")` ; `shortcut_runs` et `draw_caption` dessinent une légende avec sa
lettre mise en évidence en un seul appel.

## Voir aussi

- [`Control` dans la référence de la bibliothèque](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md), le contrôle derrière les cases à cocher et les boutons radio
- [Widget](widget.md), et [Boîtes de dialogue et contrôles](../09-dialogs-and-controls.md)
