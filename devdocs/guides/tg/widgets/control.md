<!-- source: bb334b16b18d -->
# Control

Асоси ҳар чизе, ки равзанаи гуфтугӯ метавонад клавиатураро ба он диҳад: намуди фокусгирандаи Turbo Vision. `Control` ин [Widget](widget.md) аст, ки фокус мегирад, магар ғайрифаъол бошад, ба ҳарфи `~X~`-и худ ҷавоб медиҳад ва хосиятҳои эълоншудаашро ҳамчун аргументҳои калидии конструктор қабул мекунад. Барои унсури идоракуние, ки китобхона надорад, аз он зерсинф созед.

![Равзанаи гуфтугӯ бо шумораги миқдор, ки бар Control сохта шудааст, ва тугмаи OK](../../en/widgets/shots/control.svg)

## Дар нишонагузорӣ

Нимаи нишонагузории унсури идоракунӣ эълон мекунад, ки он чиро нигоҳ медорад; чӣ тавр кашида мешавад ва тугмаҳо чӣ мекунанд, кори нимаи дастнавис аст (`stepper.py` дар паҳлӯи `stepper.nml`):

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

Дар равзанаи гуфтугӯ ҷойгир карда шуда, он мисли ҳар унсури идоракунӣ аст: `Stepper:` бо `text: "~Q~uantity"`, `value: 3`, ва тартиби Tab-и равзанаи гуфтугӯ, ҳарфи он ва `disabled` дарҳол кор мекунанд.

## Дар Python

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

`take_declared` он чизест, ки `Stepper(value=3)`-ро ба кор меандозад: ҳар қимати реактивие, ки синф эълон мекунад, аргументи калидӣ аст. Унсури идоракунии якуми равзанаи гуфтугӯ клавиатураро мегирад, бинобар ин акс шуморагро дар фокус нишон медиҳад.

Ҷадвали услубҳо онро аз рӯи номи синф, қисмҳо ва ҳолатҳояш услуб медиҳад (тағйирёбандаҳои худи мавзӯъ онро дар намуди равзанаи гуфтугӯ нигоҳ медоранд):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## Он ба Widget чӣ илова мекунад

| Ном | Чист |
|---|---|
| `accepts_focus` | Атрибути синф: оё он клавиатураро мегирифт, агар фаъол мебуд. Барои [Label](label.md) `False`. |
| `disabled` | Онро аз тартиби Tab берун мекунад ва хокистарӣ месозад; `inert` то он даме рост аст, ки худи он ё яке аз аҷдодонаш ғайрифаъол бошад. |
| `can_focus` | Ба `accepts_focus and not inert` пайваст аст: онро хонед, ба он қимат таъин накунед. |
| `key` | Он чиро, ки таҳрир мекунад, бо ном, барои саҳифае, ки унсурҳои идоракунии худро аз рӯи он қимати аввала медиҳад ва ҷамъ меорад. |
| `shortcut` | Ҳисобшаванда: ҳарфи `~letter~`-и `text`-и он, бо ҳарфи хурд, ё `""`. |
| `shortcut_match(letter)` | Оё ҳарф ҳоло ба он мерасад. |
| `activate(letter)` | Ҳарф чӣ мекунад: фокус медиҳад, магар зерсинф бештар гӯяд (тугма пахш мешавад). |
| `on_mouse_click` | Ҳангоми пахши тугмаи чап фокус медиҳад ва ҳеҷ чизро аз худ намекунад: дар аз нав муайянкунӣ онро аввал даъват кунед. |

`parse_shortcut("~O~K")` `("OK", 0, "o")` медиҳад; `shortcut_runs` ва `draw_caption` навиштаҷотро бо ҳарфи равшаншудааш дар як даъват мекашанд.

## Инчунин нигаред

- [`Control` дар маълумотномаи китобхона](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md), унсури идоракунӣ дар пушти қуттиҳои интихоб ва тугмаҳои радио
- [Widget](widget.md) ва [Равзанаҳои гуфтугӯ ва унсурҳои идоракунӣ](../09-dialogs-and-controls.md)
