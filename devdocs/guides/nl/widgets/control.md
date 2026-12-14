<!-- source: bb334b16b18d -->
# Control

De basis van alles waarin een dialoogvenster het toetsenbord kan plaatsen: de focusbare view van Turbo Vision. Een
`Control` is een [Widget](widget.md) die de focus neemt tenzij ze uitgeschakeld is, op haar `~X~`-letter reageert en
haar gedeclareerde eigenschappen als keywordargumenten van de constructor aanneemt. Maak er een subklasse van voor een
besturingselement dat de bibliotheek niet heeft.

![Een dialoogvenster met een aantalteller, gebouwd op Control, en een OK-knop](../../en/widgets/shots/control.svg)

## In opmaak

De opmaakhelft van een besturingselement declareert wat het bevat; hoe het tekent en wat toetsen doen hoort bij de
handgeschreven helft (`stepper.py` naast `stepper.nml`):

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

In een dialoogvenster geplaatst is het zoals elk besturingselement: `Stepper:` met `text: "~Q~uantity"`, `value: 3`,
en de Tab-volgorde van het dialoogvenster, de letter en `disabled` werken meteen.

## In Python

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

`take_declared` is wat `Stepper(value=3)` laat werken: elke reactieve waarde die de klasse declareert is een keyword.
Het eerste besturingselement van het dialoogvenster neemt het toetsenbord, dus de afbeelding toont de teller met de
focus.

Een stylesheet stijlt het via zijn klassenaam, zijn delen en toestanden (de eigen variabelen van het thema houden het
in de stijl van het dialoogvenster):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## Wat het aan Widget toevoegt

| Naam | Wat het is |
|---|---|
| `accepts_focus` | Klasse-attribuut: of het het toetsenbord zou nemen als het ingeschakeld is. `False` voor een [Label](label.md). |
| `disabled` | Haalt het uit de Tab-volgorde en maakt het grijs; `inert` is waar zolang het of een voorouder uitgeschakeld is. |
| `can_focus` | Gebonden aan `accepts_focus and not inert`: lees het, wijs het niet toe. |
| `key` | Wat het bewerkt, bij naam, voor een pagina die haar besturingselementen daarmee vult en uitleest. |
| `shortcut` | Berekend: de `~letter~` van zijn `text`, in kleine letters, of `""`. |
| `shortcut_match(letter)` | Of de letter het nu bereikt. |
| `activate(letter)` | Wat de letter doet: de focus geven, tenzij een subklasse meer zegt (een knop wordt ingedrukt). |
| `on_mouse_click` | Neemt de focus bij een linkerklik en claimt niets: roep het eerst aan vanuit een override. |

`parse_shortcut("~O~K")` geeft `("OK", 0, "o")`; `shortcut_runs` en `draw_caption` tekenen een opschrift met zijn
letter gemarkeerd in één aanroep.

## Zie ook

- [`Control` in de bibliotheekreferentie](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md), het besturingselement achter selectievakjes en keuzerondjes
- [Widget](widget.md), en [Dialoogvensters en besturingselementen](../09-dialogs-and-controls.md)
