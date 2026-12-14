<!-- source: bb334b16b18d -->
# Control

Pamats visam, kam dialogs var nodot tastatūru: Turbo Vision fokusējamais skats. `Control` ir [Widget](widget.md),
kas saņem fokusu, ja vien nav atspējots, atsaucas uz savu `~X~` burtu un savas deklarētās īpašības pieņem kā
konstruktora atslēgvārdus. Atvasiniet no tā vadīklu, kuras bibliotēkā nav.

![Dialogs ar daudzuma regulētāju, kas veidots uz Control, un pogu OK](../../en/widgets/shots/control.svg)

## Iezīmēšanā

Vadīklas iezīmēšanas puse deklarē, ko tā glabā; kā tā zīmējas un ko dara taustiņi, nosaka ar roku rakstītā puse
(`stepper.py` blakus `stepper.nml`):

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

Dialogā tā ir kā jebkura vadīkla: `Stepper:` ar `text: "~Q~uantity"`, `value: 3`, un dialoga Tab secība, tās burts
un `disabled` darbojas uzreiz.

## Python kodā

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

`take_declared` ir tas, kas ļauj darboties `Stepper(value=3)`: katra reaktīvā vērtība, ko klase deklarē, ir
atslēgvārds. Dialoga pirmā vadīkla saņem tastatūru, tāpēc attēlā regulētājs ir fokusā.

Stila lapa to stilizē pēc klases nosaukuma, daļām un stāvokļiem (tēmas pašas mainīgie to uztur dialoga izskatā):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## Ko tas pievieno Widget

| Nosaukums | Kas tas ir |
|---|---|
| `accepts_focus` | Klases atribūts: vai tas saņemtu tastatūru, ja būtu iespējots. [Label](label.md) tas ir `False`. |
| `disabled` | Izņem to no Tab secības un padara pelēku; `inert` ir patiess, kamēr tas vai kāds sencis ir atspējots. |
| `can_focus` | Piesaistīts `accepts_focus and not inert`: lasiet to, nepiešķiriet. |
| `key` | Ko tas rediģē, pēc nosaukuma, lapai, kas pēc tā iepriekš aizpilda un savāc savas vadīklas. |
| `shortcut` | Aprēķināta vērtība: tā `text` `~burts~` mazajiem burtiem vai `""`. |
| `shortcut_match(letter)` | Vai burts to tagad sasniedz. |
| `activate(letter)` | Ko burts dara: fokusē, ja vien apakšklase nenosaka vairāk (poga tiek nospiesta). |
| `on_mouse_click` | Fokusē pie kreisās pogas nospiešanas un neko nepiesavinās: pārrakstītā metodē izsauciet to vispirms. |

`parse_shortcut("~O~K")` dod `("OK", 0, "o")`; `shortcut_runs` un `draw_caption` uzraksta tekstu ar izceltu burtu
vienā izsaukumā.

## Skatīt arī

- [`Control` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md), vadīkla aiz izvēles rūtiņām un radiopogām
- [Widget](widget.md) un [Dialogi un vadīklas](../09-dialogs-and-controls.md)
