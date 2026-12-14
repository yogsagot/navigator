<!-- source: bb334b16b18d -->
# Control

Pagrindas visko, į ką dialogo langas gali nukreipti klaviatūrą: Turbo Vision fokusuojamas rodinys. `Control` yra
[Widget](widget.md), kuris gauna fokusą, nebent yra išjungtas, atsiliepia į savo `~X~` raidę ir priima deklaruotas
savybes kaip konstruktoriaus raktinius argumentus. Paveldėkite iš jo valdymo elementą, kurio biblioteka neturi.

![Dialogo langas su kiekio keitikliu, sukurtu iš Control, ir mygtuku OK](../../en/widgets/shots/control.svg)

## Žymėjime

Valdymo elemento žymėjimo pusė deklaruoja, ką jis laiko; kaip jis piešiamas ir ką daro klavišai – ranka rašytos
pusės reikalas (`stepper.py` šalia `stepper.nml`):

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

Įdėtas į dialogo langą, jis elgiasi kaip bet kuris valdymo elementas: `Stepper:` su `text: "~Q~uantity"`, `value: 3`,
ir dialogo lango Tab tvarka, jo raidė bei `disabled` veikia iš karto.

## Python kalba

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

Būtent `take_declared` leidžia veikti `Stepper(value=3)`: kiekviena klasės deklaruota reaktyvioji reikšmė yra
raktinis argumentas. Klaviatūrą gauna pirmasis dialogo lango valdymo elementas, todėl paveikslėlyje keitiklis
sufokusuotas.

Stilių lapas jį stilizuoja pagal klasės pavadinimą, dalis ir būsenas (paties temos kintamieji išlaiko jį dialogo
lango išvaizdos):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## Ką jis prideda prie Widget

| Pavadinimas | Kas tai yra |
|---|---|
| `accepts_focus` | Klasės atributas: ar jis gautų klaviatūrą, jei būtų įjungtas. [Label](label.md) – `False`. |
| `disabled` | Pašalina jį iš Tab tvarkos ir papilkina; `inert` yra true, kol jis ar kuris nors protėvis išjungtas. |
| `can_focus` | Susietas su `accepts_focus and not inert`: skaitykite jį, nepriskirkite. |
| `key` | Ką jis redaguoja, pagal pavadinimą, puslapiui, kuris pagal jį užpildo ir surenka savo valdymo elementus. |
| `shortcut` | Apskaičiuojamoji reikšmė: jo `text` `~raidė~` mažąja raide arba `""`. |
| `shortcut_match(letter)` | Ar raidė dabar jį pasiekia. |
| `activate(letter)` | Ką daro raidė: suteikia fokusą, nebent poklasis nurodo daugiau (mygtukas paspaudžiamas). |
| `on_mouse_click` | Suteikia fokusą paspaudus kairįjį mygtuką ir nieko nepasisavina: perrašydami pirmiausia iškvieskite jį. |

`parse_shortcut("~O~K")` grąžina `("OK", 0, "o")`; `shortcut_runs` ir `draw_caption` vienu iškvietimu nupiešia
antraštę su paryškinta raide.

## Taip pat žr.

- [`Control` bibliotekos žinyne](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md) – valdymo elementas, esantis už žymimųjų langelių ir perjungiklių
- [Widget](widget.md) ir [Dialogo langai ir valdymo elementai](../09-dialogs-and-controls.md)
