<!-- source: 0c7682ce2495 -->
# OptionStrip

Ряд опцій вікна, кожна -- коротка мітка в дужках, що світиться, поки опцію ввімкнено, і перемикається клацанням,
як опції редактора й переглядача на їхній нижній рамці: `═[↩]═[¶]═`. Кожен елемент -- це команда: чи світиться він,
визначає відповідь `checks` команди, чи він недоступний (сірий) -- її `enables`, тож смуга й меню ніколи не можуть
розходитися.

![Вікно зі смугою опцій на нижній рамці, Wrap світиться, а Hidden -- ні](../../en/widgets/shots/option-strip.svg)

## У розмітці

```nml
from navml.widgets.option_strip import OptionStrip
from navml.widgets.window import Window

#: A window with its options on the bottom frame, right-aligned.
NotesWindow(Window):
    title: "Notes"

    OptionStrip:
        id: options
        target: root
        room: max(0, parent.width - 6)
        width: self.used_width
        height: 1
        anchors:
            right: 3
            bottom: 0
```

Елементи -- це `OptionItem`, мітки яких є об'єктами, що викликаються, тож їх задають із написаної вручну половини,
після конструктора: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`.

## У Python

<!-- shot: 40x9 -->
```python
from navkit.commands import Command
from navkit.reactive import bind, reactive
from navml.widgets.option_strip import OptionItem, OptionStrip
from navml.widgets.window import Window


class ToggleWrap(Command):
    title = "Wrap lines"


class ToggleHidden(Command):
    title = "Show hidden characters"


class Notes(Window):
    keys = {"ctrl+w": ToggleWrap}

    wrap: bool = reactive(True)
    hidden: bool = reactive(False)

    def checks(self, command):
        if isinstance(command, ToggleWrap):
            return self.wrap
        if isinstance(command, ToggleHidden):
            return self.hidden
        return super().checks(command)

    async def on_toggle_wrap(self, command) -> bool:
        self.wrap = not self.wrap
        return True

    async def on_toggle_hidden(self, command) -> bool:
        self.hidden = not self.hidden
        return True


def example() -> Notes:
    notes = Notes(title="Notes", x=2, y=1, width=36, height=7)
    strip = OptionStrip(parent=notes)
    strip.target = notes
    strip.items = (
        OptionItem(ToggleWrap, lambda: "Wrap", tooltip=lambda: "Wrap long lines"),
        OptionItem(ToggleHidden, lambda: "Hidden", tooltip=lambda: "Show tabs and line ends"),
    )
    strip.room = bind(lambda s: max(0, s.parent.width - 6))
    strip.width = bind(lambda s: s.used_width)
    strip.height = 1
    strip.x = bind(lambda s: s.parent.width - s.width - 3)
    strip.y = bind(lambda s: s.parent.height - 1)
    return notes
```

Смуга малює лише свої елементи, нічого між ними, тож на рамці крізь неї видно власну лінію рамки. Вона бере кольори
того, у чому стоїть; таблиця стилів бібліотеки не має правила, яке відрізняло б елемент, що світиться, від решти,
тож задайте його там, де смуга стоїть:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (клавіша вікна) і клацання на `[Wrap]` виконують ту саму команду, і смуга світиться за тією самою відповіддю;
нікому не треба їй про це казати.

## Властивості

| Властивість | Типово | Що це |
|---|---|---|
| `items` | `()` | Елементи `OptionItem`, зліва направо. Замінюються, ніколи не змінюються на місці. |
| `target` | `None` | Чиї це опції: віджет, з якого починається команда клацання і чиї `checks` та `enables` дають відповідь. |
| `room` | `0` | Скільки є стовпців; елементи, які б їх перевищили, пропускаються, починаючи з останнього. |
| `used_width` | обчислюване | Скільки займають показані елементи, щоб до цього прив'язати `width`. |

`OptionItem(command, label, lit=None, tooltip=None)`:

| Поле | Що це |
|---|---|
| `command` | Команда, яку виконує клацання, клас або екземпляр. |
| `label` | Об'єкт, що викликається й дає текст між дужками; `""` поки що пропускає елемент. |
| `lit` | Об'єкт, що викликається й перевизначає `checks` команди: світіння для значення, а не для перемикача. |
| `tooltip` | Об'єкт, що викликається й дає опис елемента; після нього додається клавіша, призначена його команді. |

`option_label(word, (unicode, nerd), glyphs)` вибирає символ, який може намалювати рівень гліфів термінала, а інакше
слово. Частина `::item` приймає стани `:checked` (увімкнено) і `:disabled` (її команду не можна виконати).

## Див. також

- [`OptionStrip` у довіднику бібліотеки](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), на рамці якого вона зазвичай стоїть
- [Події, команди та клавіші](../05-events-commands-keys.md) про `checks` і `enables`
