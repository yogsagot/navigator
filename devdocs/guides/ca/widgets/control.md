<!-- source: bb334b16b18d -->
# Control

La base de tot allò on un quadre de diàleg pot posar el teclat: la vista amb focus de Turbo Vision. Un `Control` és
un [Widget](widget.md) que pren el focus tret que estigui desactivat, respon a la seva lletra `~X~` i accepta les
propietats que declara com a arguments de paraula clau del constructor. Feu-ne una subclasse per a un control que la
biblioteca no tingui.

![Un quadre de diàleg amb un selector de quantitat, construït sobre Control, i un botó OK](../../en/widgets/shots/control.svg)

## En marcatge

La meitat de marcatge d'un control declara què conté; com es pinta i què fan les tecles és cosa de la meitat escrita a
mà (`stepper.py` al costat de `stepper.nml`):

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

Posat en un quadre de diàleg és com qualsevol altre control: `Stepper:` amb `text: "~Q~uantity"`, `value: 3`, i
l'ordre de tabulació del diàleg, la seva lletra i `disabled` funcionen de seguida.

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

`take_declared` és el que fa que `Stepper(value=3)` funcioni: cada valor reactiu que la classe declara és un argument
de paraula clau. El primer control del quadre de diàleg pren el teclat, de manera que la imatge mostra el selector amb
el focus.

Un full d'estils li dona estil pel nom de la classe, les seves parts i els seus estats (les variables pròpies del tema
el mantenen amb l'aspecte del diàleg):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## Què afegeix a Widget

| Nom | Què és |
|---|---|
| `accepts_focus` | Atribut de classe: si prendria el teclat en cas d'estar activat. `False` per a un [Label](label.md). |
| `disabled` | El treu de l'ordre de tabulació i el posa en gris; `inert` és cert mentre ell o un avantpassat està desactivat. |
| `can_focus` | Vinculat a `accepts_focus and not inert`: llegiu-lo, no l'assigneu. |
| `key` | Què edita, per nom, per a una pàgina que inicialitza i recull els seus controls per aquest nom. |
| `shortcut` | Calculat: la `~lletra~` del seu `text`, en minúscula, o `""`. |
| `shortcut_match(letter)` | Si la lletra l'arriba a ell en aquest moment. |
| `activate(letter)` | Què fa la lletra: donar-li el focus, tret que una subclasse digui més (un botó es prem). |
| `on_mouse_click` | Pren el focus en prémer el botó esquerre i no reclama res: crideu-lo primer des d'una sobreescriptura. |

`parse_shortcut("~O~K")` dona `("OK", 0, "o")`; `shortcut_runs` i `draw_caption` pinten un rètol amb la seva lletra
ressaltada en una sola crida.

## Vegeu també

- [`Control` a la referència de la biblioteca](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md), el control que hi ha darrere de les caselles de selecció i els botons d'opció
- [Widget](widget.md), i [Quadres de diàleg i controls](../09-dialogs-and-controls.md)
