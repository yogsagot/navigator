<!-- source: bb334b16b18d -->
# Control

Msingi wa kila kitu ambacho kisanduku cha mazungumzo kinaweza kukipa kibodi: mwonekano wa Turbo Vision unaoweza kulengwa. `Control` ni [Widget](widget.md) inayopokea lengo isipozimwa, inaitikia herufi yake ya `~X~`, na inapokea sifa (property) zake zilizotangazwa kama hoja za neno kuu za kiunda (constructor keyword). Iunde darasa dogo (subclass) kwa kidhibiti ambacho maktaba haina.

![Kisanduku cha mazungumzo chenye kibadilishi cha idadi, kilichojengwa juu ya Control, na kitufe cha OK](../../en/widgets/shots/control.svg)

## Katika markup

Nusu ya markup ya kidhibiti hutangaza kile kinachoshikilia; jinsi kinavyochora na kile vitufe hufanya ni kazi ya nusu iliyoandikwa kwa mkono (`stepper.py` kando ya `stepper.nml`):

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

Kikiwekwa katika kisanduku cha mazungumzo ni kama kidhibiti kingine chochote: `Stepper:` yenye `text: "~Q~uantity"` na `value: 3`, na mpangilio wa Tab wa kisanduku, herufi yake na `disabled` hufanya kazi mara moja.

## Katika Python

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

`take_declared` ndiyo inayofanya `Stepper(value=3)` ifanye kazi: kila thamani tendaji (reactive) ambayo darasa linatangaza ni neno kuu. Kidhibiti cha kwanza cha kisanduku hupokea kibodi, kwa hiyo picha inaonyesha kibadilishi kikiwa kinalengwa.

Laha ya mitindo huipa mtindo kwa jina la darasa lake, sehemu zake na hali zake (vigeu vya mandhari yenyewe huiweka katika mwonekano wa kisanduku):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## Kile inachoongeza kwa Widget

| Jina | Ni nini |
|---|---|
| `accepts_focus` | Atribuuti ya darasa: ikiwa ingepokea kibodi kama ingewashwa. `False` kwa [Label](label.md). |
| `disabled` | Huiondoa katika mpangilio wa Tab na kuifanya kijivu; `inert` ni kweli wakati yenyewe au babu wake amezimwa. |
| `can_focus` | Imefungwa kwa `accepts_focus and not inert`: isome, usiipe thamani. |
| `key` | Kile inachohariri, kwa jina, kwa ukurasa unaoweka thamani za awali za vidhibiti vyake na kuzikusanya kwa jina hilo. |
| `shortcut` | Iliyokokotolewa: herufi ya `~letter~` ya `text` yake, herufi ndogo, au `""`. |
| `shortcut_match(letter)` | Ikiwa herufi inaifikia sasa. |
| `activate(letter)` | Kile herufi hufanya: kulenga, isipokuwa darasa dogo liseme zaidi (kitufe hubonyezwa). |
| `on_mouse_click` | Hulenga kwa kubonyeza kitufe cha kushoto, na haidai chochote: iite kwanza kutoka kwa ubatilishaji. |

`parse_shortcut("~O~K")` hutoa `("OK", 0, "o")`; `shortcut_runs` na `draw_caption` huchora maelezo (caption) pamoja na herufi yake iliyoangaziwa kwa mwito mmoja.

## Tazama pia

- [`Control` katika marejeo ya maktaba](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md), kidhibiti kilicho nyuma ya visanduku vya kuteua na vitufe vya redio
- [Widget](widget.md), na [Visanduku vya mazungumzo](../09-dialogs-and-controls.md)
