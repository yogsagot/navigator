<!-- source: bb334b16b18d -->
# Control

Основата на сè во што дијалогот може да ја стави тастатурата: фокусирачкиот поглед (view) на Turbo Vision.
`Control` е [Widget](widget.md) што го зема фокусот освен ако не е оневозможен, одговара на својата буква `~X~` и
своите декларирани својства ги прима како клучни зборови на конструкторот. Наследете ја за контрола што
библиотеката ја нема.

![Дијалог со бројач на количина, изграден на Control, и копче OK](../../en/widgets/shots/control.svg)

## Во јазикот за означување

Половината со означување на контролата декларира што таа содржи; како се исцртува и што прават тастерите е работа
на рачно напишаната половина (`stepper.py` покрај `stepper.nml`):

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

Поставена во дијалог, таа е како секоја контрола: `Stepper:` со `text: "~Q~uantity"`, `value: 3`, и редоследот со
Tab на дијалогот, нејзината буква и `disabled` веднаш работат.

## Во Python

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

`take_declared` е она што овозможува `Stepper(value=3)` да работи: секоја реактивна вредност што класата ја
декларира е клучен збор. Првата контрола на дијалогот ја зема тастатурата, па сликата го прикажува бројачот во
фокус.

Листот со стилови ја стилизира по името на нејзината класа, нејзините делови и состојби (сопствените променливи на
темата ја држат во изгледот на дијалогот):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## Што додава на Widget

| Име | Што е |
|---|---|
| `accepts_focus` | Атрибут на класата: дали би ја земала тастатурата ако е овозможена. `False` за [Label](label.md). |
| `disabled` | Ја вади од редоследот со Tab и ја прави сива; `inert` е вистинито додека таа или некој нејзин предок е оневозможен. |
| `can_focus` | Врзано за `accepts_focus and not inert`: читајте го, не доделувајте му вредност. |
| `key` | Што уредува, по име, за страница што ги пополнува и собира своите контроли според него. |
| `shortcut` | Пресметано: буквата `~letter~` од нејзиниот `text`, со мала буква, или `""`. |
| `shortcut_match(letter)` | Дали буквата стигнува до неа сега. |
| `activate(letter)` | Што прави буквата: го поставува фокусот, освен ако подкласата не каже повеќе (копчето се притиска). |
| `on_mouse_click` | Го поставува фокусот при притисок на левото копче и не презема ништо: повикајте го прво од препокривањето. |

`parse_shortcut("~O~K")` дава `("OK", 0, "o")`; `shortcut_runs` и `draw_caption` исцртуваат натпис со
нагласена буква во еден повик.

## Видете исто така

- [`Control` во референцата за библиотеката](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md), контролата зад полињата за избор и радио копчињата
- [Widget](widget.md) и [Дијалози и контроли](../09-dialogs-and-controls.md)
