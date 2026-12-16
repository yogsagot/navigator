<!-- source: bb334b16b18d -->
# Control

Pamats vysam, kam dialogs var nūdūt tastaturu: Turbo Vision fokusejamais skots. `Control` ir [Widget](widget.md), kas daboj fokusu, ka viņ nav atslēgts, atbiļd iz sova burta `~X~` i pījem sovys deklarātuos eipašeibys kai konstruktora atslāgvuorda argumentus. Taisit juo apakšklasi vadeiklai, kuras bibliotekā nav.

![Dialogs ar daudzuma skaiteituoju, taiseitu iz Control pamata, i pogu OK](../../en/widgets/shots/control.svg)

## Īzeimēšonā

Vadeiklys īzeimēšonys puse deklarej, kū jei tur; kai jei zeimej i kū dora tausteni, ir ar rūku raksteituos pusis dorbs (`stepper.py` blokus `stepper.nml`):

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

Dialogā jei ir kai kura cyta vadeikla: `Stepper:` ar `text: "~Q~uantity"`, `value: 3`, i dialoga tabulacejis seceiba, juos burts i `disabled` dorbojās tyuleņ.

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

`take_declared` ir tys, kas ļaun `Stepper(value=3)` dorbuotīs: kotra reaktiva vierteiba, kū klase deklarej, ir atslāgvuords. Dialoga pyrmuo vadeikla daboj tastaturu, tuodēļ attālā skaiteituojs ir fokusā.

Stilu lopa jū stilizej piec juos klasis vuorda, daļom i stuovūkļim (temys pošys maineigī jū patur dialoga izskotā):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## Kū jis pīlik Widget

| Vuords | Kas tys ir |
|---|---|
| `accepts_focus` | Klasis atributs: voi jei pajimtu tastaturu, ka byutu īslāgta. `False` lūgreikam [Label](label.md). |
| `disabled` | Izjem jū nu tabulacejis seceibys i padora palāku; `inert` ir patīss, cikom jei voi kaids juos sencs ir atslēgts. |
| `can_focus` | Pīsaisteits pī `accepts_focus and not inert`: nūlasit jū, napīškirit jam vierteibys. |
| `key` | Kū jei loboj, piec vuorda, lopai, kura piec juo īstota i savuoc sovys vadeiklys. |
| `shortcut` | Aprēķinuota vierteiba: juos `text` burts `~letter~` mozajuos burtuos, voi `""`. |
| `shortcut_match(letter)` | Voi burts jū tagad sasnīdz. |
| `activate(letter)` | Kū burts dora: nūdūd fokusu, ka viņ apakšklase nasoka vairuok (poga nūsaspīž). |
| `on_mouse_click` | Nūdūd fokusu pi kreisuos pogys nūspīsšonys i nūtykumu sev napaturi: puorraksteitajā metodē izsaukit jū pyrmū. |

`parse_shortcut("~O~K")` dūd `("OK", 0, "o")`; `shortcut_runs` i `draw_caption` vīnā izsaukumā zeimej parakstu ar izgaismuotu burtu.

## Verīs ari

- [`Control` bibliotekys rūkysgruomotā](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md), vadeikla, kas stuov aiz atzeimes laukim i izlūsis pogom
- [Widget](widget.md), i [Dialogi i vadeiklys](../09-dialogs-and-controls.md)
