<!-- source: bb334b16b18d -->
# Control

Основа свега у шта дијалог може да усмери тастатуру: фокусабилни поглед из Turbo Vision-а. `Control` је
[Widget](widget.md) који прима фокус осим ако је онемогућен, одазива се на своје слово `~X~` и прима своја
декларисана својства као именоване аргументе конструктора. Изведите поткласу из њега за контролу коју библиотека
нема.

![Дијалог са бројачем количине, изграђеним на Control, и дугметом OK](../../en/widgets/shots/control.svg)

## У означавању

Половина контроле у означавању декларише шта она садржи; како се исцртава и шта тастери раде припада ручно писаној
половини (`stepper.py` поред `stepper.nml`):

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

Постављена у дијалог, понаша се као свака контрола: `Stepper:` са `text: "~Q~uantity"`, `value: 3`, и редослед
Tab-а у дијалогу, њено слово и `disabled` одмах раде.

## У Python-у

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

`take_declared` је оно што омогућава да `Stepper(value=3)` ради: свака реактивна вредност коју класа декларише
постаје именовани аргумент. Прва контрола дијалога прима тастатуру, па слика приказује бројач у фокусу.

Табела стилова га стилизује по имену класе, деловима и стањима (сопствене променљиве теме задржавају га у изгледу
дијалога):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## Шта додаје класи Widget

| Име | Шта је |
|---|---|
| `accepts_focus` | Атрибут класе: да ли би примила тастатуру да је омогућена. `False` за [Label](label.md). |
| `disabled` | Избацује је из редоследа Tab-а и засивљује је; `inert` је тачно док је она или неки предак онемогућен. |
| `can_focus` | Везано за `accepts_focus and not inert`: читајте га, не додељујте му вредност. |
| `key` | Шта уређује, по имену, за страницу која по њему попуњава и прикупља своје контроле. |
| `shortcut` | Израчуната вредност: слово `~letter~` из њеног `text`, малим словом, или `""`. |
| `shortcut_match(letter)` | Да ли слово сада стиже до ње. |
| `activate(letter)` | Шта слово ради: даје фокус, осим ако поткласа не каже више (дугме се притиска). |
| `on_mouse_click` | Даје фокус на притисак левог тастера и ништа не присваја: позовите га прво из преклопљене методе. |

`parse_shortcut("~O~K")` даје `("OK", 0, "o")`; `shortcut_runs` и `draw_caption` исцртавају натпис са истакнутим
словом у једном позиву.

## Видети такође

- [`Control` у референтном приручнику библиотеке](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md), контрола иза поља за потврду и радио дугмади
- [Widget](widget.md) и [Дијалози и контроле](../09-dialogs-and-controls.md)
