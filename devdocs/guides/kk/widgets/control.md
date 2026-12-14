<!-- source: bb334b16b18d -->
# Control

Диалог терезесі пернетақтаны бере алатын барлық нәрсенің негізі: Turbo Vision-ның фокус алатын көрінісі. `Control` --
бұл [Widget](widget.md), ол ажыратылмаған болса фокус алады, өзінің `~X~` әрпіне жауап береді және жарияланған
қасиеттерін конструктордың кілттік аргументтері ретінде қабылдайды. Кітапханада жоқ басқару элементі үшін одан ішкі
класс жасаңыз.

![Control негізінде құрылған сан таңдағышы және OK батырмасы бар диалог терезесі](../../en/widgets/shots/control.svg)

## Белгілеуде

Басқару элементінің белгілеу жартысы оның нені сақтайтынын жариялайды; оның қалай сызылатыны және пернелердің не
істейтіні -- қолмен жазылған жартысының ісі (`stepper.nml` жанындағы `stepper.py`):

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

Диалог терезесіне қойылғанда ол кез келген басқару элементі сияқты: `text: "~Q~uantity"`, `value: 3` мәндері бар
`Stepper:`, ал диалог терезесінің Tab реті, оның әрпі және `disabled` бірден жұмыс істейді.

## Python-да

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

`Stepper(value=3)` жазбасын жұмыс істететін -- `take_declared`: класс жариялаған әрбір реактивті мән кілттік
аргумент болады. Пернетақтаны диалог терезесінің бірінші басқару элементі алады, сондықтан суретте сан таңдағышы
фокуста тұр.

Стильдер кестесі оны класс атауы, бөліктері мен күйлері бойынша безендіреді (теманың өз айнымалылары оны диалог
терезесінің көрінісінде ұстайды):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## Widget-ке не қосады

| Атауы | Бұл не |
|---|---|
| `accepts_focus` | Класс атрибуты: қосулы болса, пернетақтаны алар ма еді. [Label](label.md) үшін `False`. |
| `disabled` | Оны Tab ретінен шығарып, сұр түске бояйды; ол немесе оның ата-бабасы ажыратылған кезде `inert` ақиқат. |
| `can_focus` | `accepts_focus and not inert` мәніне байланған: оны оқыңыз, мән меншіктемеңіз. |
| `key` | Ол нені өңдейді, атауы бойынша: басқару элементтерін сол атау бойынша толтырып, жинайтын бет үшін. |
| `shortcut` | Есептелетін мән: оның `text` мәтініндегі `~letter~`, кіші әріппен, немесе `""`. |
| `shortcut_match(letter)` | Әріп оған қазір жете ме. |
| `activate(letter)` | Әріп не істейді: фокустайды, егер ішкі класс одан көбін айтпаса (батырма басылады). |
| `on_mouse_click` | Сол жақ басуда фокустайды және ештеңені иеленбейді: қайта анықтаған әдістен оны бірінші шақырыңыз. |

`parse_shortcut("~O~K")` мәні `("OK", 0, "o")` береді; `shortcut_runs` және `draw_caption` жазуды оның әрпі
ерекшеленген күйде бір шақыруда сызады.

## Сондай-ақ қараңыз

- [`Control` кітапхана анықтамалығында](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md), жалаушалар мен ауыстырып-қосқыштардың негізіндегі басқару элементі
- [Widget](widget.md) және [Диалог терезелері және басқару элементтері](../09-dialogs-and-controls.md)
