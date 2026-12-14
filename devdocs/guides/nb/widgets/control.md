<!-- source: bb334b16b18d -->
# Control

Grunnlaget for alt en dialogboks kan gi tastaturet til: Turbo Visions fokuserbare visning. En `Control` er en [Widget](widget.md) som tar fokus med mindre den er deaktivert, svarer på sin `~X~`-bokstav og tar sine deklarerte egenskaper som konstruktørens nøkkelordargumenter. Lag en underklasse av den for en kontroll biblioteket ikke har.

![En dialogboks med en antallsvelger bygd på Control, og en OK-knapp](../../en/widgets/shots/control.svg)

## I markering

En kontrolls markeringshalvdel deklarerer hva den inneholder; hvordan den tegnes og hva tastene gjør, hører til den håndskrevne halvdelen (`stepper.py` ved siden av `stepper.nml`):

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

Plassert i en dialogboks er den som enhver kontroll: `Stepper:` med `text: "~Q~uantity"`, `value: 3`, og dialogboksens Tab-rekkefølge, bokstaven og `disabled` virker med en gang.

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

`take_declared` er det som får `Stepper(value=3)` til å virke: hver reaktiv verdi klassen deklarerer, er et nøkkelordargument. Dialogboksens første kontroll tar tastaturet, så bildet viser velgeren med fokus.

Et stilark stiler den etter klassenavnet, delene og tilstandene (temaets egne variabler holder den i dialogboksens utseende):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## Hva den legger til Widget

| Navn | Hva det er |
|---|---|
| `accepts_focus` | Klasseattributt: om den ville tatt tastaturet hvis den var aktivert. `False` for en [Label](label.md). |
| `disabled` | Tar den ut av Tab-rekkefølgen og gjør den grå; `inert` er sann så lenge den eller en forfar er deaktivert. |
| `can_focus` | Bundet til `accepts_focus and not inert`: les den, ikke tilordne den. |
| `key` | Hva den redigerer, ved navn, for en side som fyller inn og samler kontrollene sine etter det. |
| `shortcut` | Beregnet: `~letter~` i dens `text`, med små bokstaver, eller `""`. |
| `shortcut_match(letter)` | Om bokstaven når den nå. |
| `activate(letter)` | Hva bokstaven gjør: gir fokus, med mindre en underklasse sier mer (en knapp trykkes). |
| `on_mouse_click` | Gir fokus ved et venstretrykk og gjør ikke krav på noe: kall den først fra en overstyring. |

`parse_shortcut("~O~K")` gir `("OK", 0, "o")`; `shortcut_runs` og `draw_caption` tegner en tekst med bokstaven uthevet i ett kall.

## Se også

- [`Control` i bibliotekreferansen](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md), kontrollen bak avmerkingsbokser og alternativknapper
- [Widget](widget.md), og [Dialogbokser og kontroller](../09-dialogs-and-controls.md)
