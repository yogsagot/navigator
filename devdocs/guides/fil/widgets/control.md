<!-- source: bb334b16b18d -->
# Control

Ang base ng lahat ng mapaglalagyan ng dialog box ng keyboard: ang focusable na view ng Turbo Vision. Ang `Control`
ay isang [Widget](widget.md) na tumatanggap ng focus maliban kung naka-disable ito, sumasagot sa titik nitong `~X~`,
at tumatanggap ng mga property na idineklara nito bilang mga keyword argument ng constructor. Gumawa ng subclass nito
para sa control na wala sa library.

![Isang dialog box na may stepper ng dami, na ginawa sa Control, at isang button na OK](../../en/widgets/shots/control.svg)

## Sa markup

Idinedeklara ng markup na kalahati ng control kung ano ang hawak nito; ang paraan ng pag-paint nito at ang ginagawa
ng mga key ay sa kalahating sinulat ng kamay (`stepper.py` katabi ng `stepper.nml`):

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

Kapag inilagay sa dialog box, para itong anumang control: `Stepper:` na may `text: "~Q~uantity"`, `value: 3`, at
gumagana agad ang Tab order ng dialog box, ang titik nito at ang `disabled`.

## Sa Python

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

Ang `take_declared` ang nagpapagana sa `Stepper(value=3)`: keyword ang bawat reactive na idinedeklara ng class.
Ang unang control ng dialog box ang tumatanggap ng keyboard, kaya naka-focus ang stepper sa larawan.

Ini-style ito ng isang sheet ayon sa pangalan ng class nito, sa mga part at state nito (pinananatili ito ng sariling
mga variable ng theme sa itsura ng dialog box):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## Ang idinadagdag nito sa Widget

| Pangalan | Ano ito |
|---|---|
| `accepts_focus` | Class attribute: kung tatanggapin nito ang keyboard kapag naka-enable. `False` para sa [Label](label.md). |
| `disabled` | Inaalis ito sa Tab order at ginagawang kulay-abo; true ang `inert` habang naka-disable ito o ang isang ancestor. |
| `can_focus` | Naka-bind sa `accepts_focus and not inert`: basahin ito, huwag itong i-assign. |
| `key` | Ang ine-edit nito, ayon sa pangalan, para sa pahinang nagse-seed at nangongolekta ng mga control nito ayon dito. |
| `shortcut` | Computed: ang `~letter~` ng `text` nito, maliit na titik, o `""`. |
| `shortcut_match(letter)` | Kung naaabot ito ngayon ng titik. |
| `activate(letter)` | Ang ginagawa ng titik: pag-focus, maliban kung may sinasabi pa ang isang subclass (pinipindot ang isang button). |
| `on_mouse_click` | Nagfo-focus sa left press, at walang inaangkin: tawagin muna ito mula sa isang override. |

Ibinibigay ng `parse_shortcut("~O~K")` ang `("OK", 0, "o")`; pinapaint ng `shortcut_runs` at `draw_caption` ang
isang caption na naka-highlight ang titik nito sa iisang tawag.

## Tingnan din

- [`Control` sa sanggunian ng library](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md), ang control sa likod ng mga check box at radio button
- [Widget](widget.md), at [Mga dialog at control](../09-dialogs-and-controls.md)
