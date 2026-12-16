<!-- source: bb334b16b18d -->
# Control

Диалог клавиатураны бере ала турган нерселердин баарынын негизи: Turbo Vision'дун фокус ала турган көрүнүшү.
`Control` — өчүрүлгөн болбосо фокус алган, өзүнүн `~X~` тамгасына жооп берген жана жарыяланган касиеттерин конструктордун ачкыч
сөз аргументтери катары кабыл алган [Widget](widget.md). Китепканада жок башкаруу элементи керек болсо, андан туунду
класс түзүңүз.

![Control негизинде курулган сан тандагычы жана OK баскычы бар диалог](../../en/widgets/shots/control.svg)

## Белгилөөдө

Башкаруу элементинин белгилөө жарымы эмнени кармаарын жарыялайт; кантип тартылары жана баскычтар эмне кылары кол менен
жазылган жарымдын иши (`stepper.nml` жанындагы `stepper.py`):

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

Диалогго коюлганда ал башка башкаруу элементтериндей эле: `text: "~Q~uantity"`, `value: 3` менен `Stepper:`, жана
диалогдун Tab тартиби, анын тамгасы жана `disabled` дароо иштейт.

## Python'до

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

`Stepper(value=3)` иштешине `take_declared` мүмкүндүк берет: класс жарыялаган ар бир реактивдүү маани — ачкыч сөз
аргументи. Клавиатураны диалогдун биринчи башкаруу элементи алат, ошондуктан сүрөттө сан тандагычы фокуста турат.

Стилдер таблицасы аны класстын аты, бөлүктөрү жана абалдары боюнча стилдейт (теманын өз өзгөрмөлөрү аны диалогдун
көрүнүшүндө сактайт):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## Widget'ке эмне кошот

| Аты | Эмне |
|---|---|
| `accepts_focus` | Класс атрибуту: иштетилген болсо, ал клавиатураны алмак беле. [Label](label.md) үчүн `False`. |
| `disabled` | Аны Tab тартибинен чыгарат жана боз кылат; ал же анын ата-бабаларынын бири өчүрүлгөн кезде `inert` чын болот. |
| `can_focus` | `accepts_focus and not inert` маанисине байланыштырылган: аны окуңуз, ыйгарбаңыз. |
| `key` | Ал эмнени түзөтөрү, аты боюнча: башкаруу элементтерин ушул ат менен толтуруп, чогулткан барак үчүн. |
| `shortcut` | Эсептелүүчү маани: анын `text` ичиндеги `~letter~`, кичине тамга менен, же `""`. |
| `shortcut_match(letter)` | Тамга азыр ага жетеби. |
| `activate(letter)` | Тамга эмне кылат: фокус берет, эгер туунду класс андан көптү айтпаса (баскыч басылат). |
| `on_mouse_click` | Сол баскыч басылганда фокус алат жана окуяны өзүнө алып калбайт: кайра аныктоодо аны биринчи чакырыңыз. |

`parse_shortcut("~O~K")` `("OK", 0, "o")` берет; `shortcut_runs` жана `draw_caption` аталышты тамгасы бөлүнгөн түрдө
бир чакыруу менен тартат.

## Ошондой эле караңыз

- [`Control` китепкананын маалымдамасында](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md), желекчелер менен өчүргүчтөрдүн негизиндеги башкаруу элементи
- [Widget](widget.md) жана [Диалогдор жана башкаруу элементтери](../09-dialogs-and-controls.md)
