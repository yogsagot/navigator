<!-- source: bb334b16b18d -->
# Control

Аснова ўсяго, чаму дыялог можа перадаць клавіятуру: фокусаванае прадстаўленне (view) Turbo Vision. `Control` — гэта [Widget](widget.md), які атрымлівае фокус, калі ён не адключаны, адказвае на сваю літару `~X~` і прымае аб'яўленыя ўласцівасці як ключавыя аргументы канструктара. Стварыце яго падклас для элемента кіравання, якога ў бібліятэцы няма.

![Дыялог з лічыльнікам колькасці, пабудаваным на Control, і кнопкай OK](../../en/widgets/shots/control.svg)

## У разметцы

Палова элемента кіравання ў разметцы аб'яўляе, што ён захоўвае; як ён малюецца і што робяць клавішы — справа напісанай уручную паловы (`stepper.py` побач з `stepper.nml`):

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

Змешчаны ў дыялог, ён такі ж, як любы элемент кіравання: `Stepper:` з `text: "~Q~uantity"`, `value: 3`, і парадак Tab у дыялогу, яго літара і `disabled` працуюць адразу.

## У Python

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

`take_declared` — тое, дзякуючы чаму працуе `Stepper(value=3)`: кожнае рэактыўнае значэнне, якое аб'яўляе клас, з'яўляецца ключавым аргументам. Клавіятуру атрымлівае першы элемент кіравання дыялога, таму на малюнку лічыльнік у фокусе.

Табліца стыляў афармляе яго па імені класа, яго частках і станах (уласныя пераменныя тэмы захоўваюць яго ў стылі дыялога):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## Што ён дадае да Widget

| Імя | Што гэта |
|---|---|
| `accepts_focus` | Атрыбут класа: ці атрымліваў бы ён клавіятуру, калі б быў уключаны. `False` у [Label](label.md). |
| `disabled` | Выключае яго з парадку Tab і робіць шэрым; `inert` праўдзівы, пакуль адключаны ён сам ці адзін з яго продкаў. |
| `can_focus` | Прывязаны да `accepts_focus and not inert`: чытайце яго, не прысвойвайце. |
| `key` | Што ён рэдагуе, па імені, для старонкі, якая запаўняе і збірае свае элементы кіравання па ім. |
| `shortcut` | Вылічальнае значэнне: літара `~letter~` з яго `text`, у ніжнім рэгістры, або `""`. |
| `shortcut_match(letter)` | Ці даходзіць да яго гэтая літара цяпер. |
| `activate(letter)` | Што робіць літара: перадае фокус, калі падклас не вызначае большага (кнопка націскаецца). |
| `on_mouse_click` | Перадае фокус пры націсканні левай кнопкі і нічога не забірае сабе: выклікайце яго першым з перавызначэння. |

`parse_shortcut("~O~K")` дае `("OK", 0, "o")`; `shortcut_runs` і `draw_caption` малююць подпіс з вылучанай літарай за адзін выклік.

## Глядзіце таксама

- [`Control` у даведніку па бібліятэцы](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md), элемент кіравання, што ляжыць у аснове сцяжкоў і пераключальнікаў
- [Widget](widget.md), а таксама [Дыялогі і элементы кіравання](../09-dialogs-and-controls.md)
