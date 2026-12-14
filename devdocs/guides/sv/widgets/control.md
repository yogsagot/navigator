<!-- source: bb334b16b18d -->
# Control

Basen för allt som en dialogruta kan ge tangentbordet till: Turbo Visions fokuserbara vy. En `Control` är en
[Widget](widget.md) som tar fokus om den inte är inaktiverad, svarar på sin `~X~`-bokstav och tar emot sina
deklarerade egenskaper som nyckelordsargument till konstruktorn. Gör en underklass av den för en kontroll som
biblioteket saknar.

![En dialogruta med en stegräknare för antal, byggd på Control, och en OK-knapp](../../en/widgets/shots/control.svg)

## I märkspråket

En kontrolls märkspråkshalva deklarerar vad den håller; hur den ritas och vad tangenterna gör hör till den
handskrivna halvan (`stepper.py` bredvid `stepper.nml`):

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

Placerad i en dialogruta är den som vilken kontroll som helst: `Stepper:` med `text: "~Q~uantity"`, `value: 3`, och
dialogrutans tabbordning, dess bokstav och `disabled` fungerar direkt.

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

`take_declared` är det som får `Stepper(value=3)` att fungera: varje reaktivt värde som klassen deklarerar är ett
nyckelordsargument. Dialogrutans första kontroll tar tangentbordet, så bilden visar stegräknaren med fokus.

En formatmall stilsätter den efter klassnamnet, delarna och tillstånden (temats egna variabler håller den i
dialogrutans utseende):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## Vad den lägger till Widget

| Namn | Vad det är |
|---|---|
| `accepts_focus` | Klassattribut: om den skulle ta tangentbordet när den är aktiverad. `False` för en [Label](label.md). |
| `disabled` | Tar bort den ur tabbordningen och gråar den; `inert` är sant medan den eller en förfader är inaktiverad. |
| `can_focus` | Bunden till `accepts_focus and not inert`: läs den, tilldela den inte. |
| `key` | Vad den redigerar, efter namn, för en sida som ger sina kontroller startvärden och samlar in dem efter det. |
| `shortcut` | Beräknat värde: bokstaven `~letter~` i dess `text`, med gemen, eller `""`. |
| `shortcut_match(letter)` | Om bokstaven når den just nu. |
| `activate(letter)` | Vad bokstaven gör: ger fokus, om inte en underklass säger mer (en knapp trycks ned). |
| `on_mouse_click` | Tar fokus vid ett tryck med vänster knapp och gör inte anspråk på något: anropa den först från en åsidosättning. |

`parse_shortcut("~O~K")` ger `("OK", 0, "o")`; `shortcut_runs` och `draw_caption` ritar en rubrik med dess bokstav
markerad i ett enda anrop.

## Se även

- [`Control` i biblioteksreferensen](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md), kontrollen bakom kryssrutor och alternativknappar
- [Widget](widget.md), och [Dialogrutor och kontroller](../09-dialogs-and-controls.md)
