<!-- source: bb334b16b18d -->
# Control

Основа всего, чему диалог может передать клавиатуру: фокусируемое представление Turbo Vision. `Control` -- это
[Widget](widget.md), который получает фокус, если он не отключён, отвечает на свою букву `~X~` и принимает
объявленные свойства как ключевые аргументы конструктора. Создайте его подкласс для элемента управления, которого нет
в библиотеке.

![Диалог со счётчиком количества, построенным на Control, и кнопкой OK](../../en/widgets/shots/control.svg)

## В разметке

Половина элемента управления на разметке объявляет, что он хранит; как он рисуется и что делают клавиши -- дело
написанной вручную половины (`stepper.py` рядом с `stepper.nml`):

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

В диалоге он размещается как любой элемент управления: `Stepper:` с `text: "~Q~uantity"`, `value: 3`, и порядок
Tab диалога, его буква и `disabled` сразу работают.

## На Python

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

Именно `take_declared` позволяет написать `Stepper(value=3)`: каждое реактивное значение, объявленное классом, --
ключевой аргумент. Клавиатуру получает первый элемент управления диалога, поэтому на картинке счётчик в фокусе.

Таблица стилей оформляет его по имени класса, его частям и состояниям (собственные переменные темы сохраняют вид
диалога):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## Что он добавляет к Widget

| Имя | Что это |
|---|---|
| `accepts_focus` | Атрибут класса: получал бы он клавиатуру, если бы был включён. `False` у [Label](label.md). |
| `disabled` | Убирает его из порядка Tab и делает серым; `inert` истинно, пока отключён он сам или один из предков. |
| `can_focus` | Привязано к `accepts_focus and not inert`: читайте его, не присваивайте. |
| `key` | Что он редактирует, по имени, -- для страницы, которая заполняет и собирает свои элементы управления по нему. |
| `shortcut` | Вычисляемое значение: буква `~letter~` его `text` в нижнем регистре или `""`. |
| `shortcut_match(letter)` | Доходит ли буква до него сейчас. |
| `activate(letter)` | Что делает буква: передаёт фокус, если подкласс не добавляет большего (кнопка нажимается). |
| `on_mouse_click` | Передаёт фокус при нажатии левой кнопки и ничего не забирает себе: вызывайте его первым из переопределения. |

`parse_shortcut("~O~K")` даёт `("OK", 0, "o")`; `shortcut_runs` и `draw_caption` рисуют надпись с выделенной буквой
одним вызовом.

## См. также

- [`Control` в справочнике по библиотеке](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md), элемент управления, на котором построены флажки и переключатели
- [Widget](widget.md) и [Диалоги и элементы управления](../09-dialogs-and-controls.md)
