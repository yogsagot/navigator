<!-- source: bb334b16b18d -->
# Control

Основата на всичко, в което диалоговият прозорец може да насочи клавиатурата: фокусируемият изглед на Turbo Vision.
`Control` е [Widget](widget.md), който приема фокуса, освен ако не е изключен, отговаря на буквата си `~X~` и приема
декларираните си свойства като ключови аргументи на конструктора. Създайте подклас от него за контрола, която
библиотеката няма.

![Диалогов прозорец с брояч на количество, изграден върху Control, и бутон OK](../../en/widgets/shots/control.svg)

## В маркирането

Половината на контролата в маркирането декларира какво съдържа; как се рисува и какво правят клавишите е работа на
ръчно написаната половина (`stepper.py` до `stepper.nml`):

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

Поставена в диалогов прозорец, тя е като всяка друга контрола: `Stepper:` с `text: "~Q~uantity"`, `value: 3`, и
редът за Tab на диалоговия прозорец, буквата ѝ и `disabled` работят веднага.

## В Python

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

`take_declared` е това, което позволява `Stepper(value=3)`: всяка реактивна стойност, която класът декларира, е
ключов аргумент. Първата контрола на диалоговия прозорец получава клавиатурата, затова изображението показва брояча
на фокус.

Стиловият лист го оформя по името на класа, частите и състоянията му (собствените променливи на темата го държат във
вида на диалоговия прозорец):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## Какво добавя към Widget

| Име | Какво е |
|---|---|
| `accepts_focus` | Атрибут на класа: дали би приела клавиатурата, ако е включена. `False` за [Label](label.md). |
| `disabled` | Изважда я от реда за Tab и я прави сива; `inert` е истина, докато тя или неин предшественик е изключен. |
| `can_focus` | Обвързано с `accepts_focus and not inert`: четете го, не му присвоявайте. |
| `key` | Какво редактира, по име, за страница, която попълва и събира контролите си по него. |
| `shortcut` | Изчислявана стойност: буквата `~letter~` от нейния `text`, с малка буква, или `""`. |
| `shortcut_match(letter)` | Дали буквата стига до нея в момента. |
| `activate(letter)` | Какво прави буквата: фокусиране, освен ако подклас не добави още (бутонът се натиска). |
| `on_mouse_click` | Фокусира при натискане на левия бутон и не претендира за нищо: извикайте го първо от предефиниране. |

`parse_shortcut("~O~K")` дава `("OK", 0, "o")`; `shortcut_runs` и `draw_caption` рисуват надпис с осветената му
буква с едно извикване.

## Вижте също

- [`Control` в справочника на библиотеката](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md), контролата зад квадратчетата за отметка и радио бутоните
- [Widget](widget.md) и [Диалогови прозорци и контроли](../09-dialogs-and-controls.md)
