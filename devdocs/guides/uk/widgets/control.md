<!-- source: bb334b16b18d -->
# Control

Основа всього, у що діалог може передати клавіатуру: фокусований вид (view) Turbo Vision. `Control` -- це
[Widget](widget.md), який бере фокус, якщо його не вимкнено, відповідає на свою літеру `~X~` і приймає оголошені
властивості як ключові аргументи конструктора. Успадкуйте його для елемента керування, якого в бібліотеці немає.

![Діалог із лічильником кількості, побудованим на Control, і кнопкою OK](../../en/widgets/shots/control.svg)

## У розмітці

Половина розмітки елемента керування оголошує, що він містить; як він малюється і що роблять клавіші -- справа
написаної вручну половини (`stepper.py` поруч зі `stepper.nml`):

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

У діалозі він поводиться як будь-який елемент керування: `Stepper:` з `text: "~Q~uantity"`, `value: 3`, і порядок Tab
діалогу, його літера та `disabled` працюють одразу.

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

Саме `take_declared` дає змогу писати `Stepper(value=3)`: кожне реактивне значення, яке оголошує клас, є ключовим
аргументом. Клавіатуру бере перший елемент керування діалогу, тому на малюнку лічильник у фокусі.

Таблиця стилів оформлює його за назвою класу, його частинами та станами (власні змінні теми зберігають вигляд
діалогу):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## Що він додає до Widget

| Назва | Що це |
|---|---|
| `accepts_focus` | Атрибут класу: чи брав би він клавіатуру, якби був увімкнений. `False` для [Label](label.md). |
| `disabled` | Вилучає його з порядку Tab і робить сірим; `inert` істинне, поки вимкнено його або когось із предків. |
| `can_focus` | Прив'язане до `accepts_focus and not inert`: читайте його, не присвоюйте. |
| `key` | Що він редагує, за назвою, для сторінки, яка за нею заповнює та збирає свої елементи керування. |
| `shortcut` | Обчислюване: літера `~letter~` його `text` у нижньому регістрі, або `""`. |
| `shortcut_match(letter)` | Чи доходить до нього літера зараз. |
| `activate(letter)` | Що робить літера: передає фокус, якщо підклас не каже більшого (кнопка натискається). |
| `on_mouse_click` | Передає фокус при натисканні лівої кнопки й нічого не забирає собі: викликайте його першим із перевизначення. |

`parse_shortcut("~O~K")` дає `("OK", 0, "o")`; `shortcut_runs` і `draw_caption` малюють надпис із підсвіченою
літерою одним викликом.

## Див. також

- [`Control` у довіднику бібліотеки](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md), елемент керування, що стоїть за прапорцями й перемикачами
- [Widget](widget.md) і [Діалоги](../09-dialogs-and-controls.md)
