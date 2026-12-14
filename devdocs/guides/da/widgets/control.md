<!-- source: bb334b16b18d -->
# Control

Grundlaget for alt, hvad en dialogboks kan give tastaturet til: Turbo Visions fokuserbare view. En `Control` er en
[Widget](widget.md), der tager fokus, medmindre den er deaktiveret, svarer på sit `~X~`-bogstav og tager sine
erklærede egenskaber som konstruktørens nøgleordsargumenter. Lav en underklasse af den til et kontrolelement, som
biblioteket ikke har.

![En dialogboks med en antalsvælger, bygget på Control, og en OK-knap](../../en/widgets/shots/control.svg)

## I markup

Et kontrolelements markup-halvdel erklærer, hvad det indeholder; hvordan det tegnes, og hvad tasterne gør, hører til
den håndskrevne halvdel (`stepper.py` ved siden af `stepper.nml`):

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

Placeret i en dialogboks er det som ethvert kontrolelement: `Stepper:` med `text: "~Q~uantity"`, `value: 3`, og
dialogboksens Tab-rækkefølge, dets bogstav og `disabled` virker med det samme.

## I Python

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

`take_declared` er det, der får `Stepper(value=3)` til at virke: hver reaktiv værdi, klassen erklærer, er et
nøgleordsargument. Dialogboksens første kontrolelement får tastaturet, så billedet viser vælgeren med fokus.

Et stylesheet styler den efter dens klassenavn, dens dele og tilstande (temaets egne variabler holder den i
dialogboksens udseende):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## Hvad den føjer til Widget

| Navn | Hvad det er |
|---|---|
| `accepts_focus` | Klasseattribut: om den ville tage tastaturet, hvis den var aktiveret. `False` for en [Label](label.md). |
| `disabled` | Tager den ud af Tab-rækkefølgen og gør den grå; `inert` er sand, så længe den eller en forfader er deaktiveret. |
| `can_focus` | Bundet til `accepts_focus and not inert`: læs den, tildel den ikke. |
| `key` | Hvad den redigerer, efter navn, til en side, der udfylder og indsamler sine kontrolelementer efter det. |
| `shortcut` | Beregnet: `~letter~` i dens `text`, med små bogstaver, eller `""`. |
| `shortcut_match(letter)` | Om bogstavet når den lige nu. |
| `activate(letter)` | Hvad bogstavet gør: giver fokus, medmindre en underklasse siger mere (en knap trykkes). |
| `on_mouse_click` | Giver fokus ved et venstreklik og gør ikke krav på noget: kald den først fra en tilsidesættelse. |

`parse_shortcut("~O~K")` giver `("OK", 0, "o")`; `shortcut_runs` og `draw_caption` tegner en tekst med dens bogstav
fremhævet i ét kald.

## Se også

- [`Control` i biblioteksreferencen](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md), kontrolelementet bag afkrydsningsfelter og radioknapper
- [Widget](widget.md) og [Dialogbokse og kontrolelementer](../09-dialogs-and-controls.md)
