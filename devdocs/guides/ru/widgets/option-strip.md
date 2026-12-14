<!-- source: 0c7682ce2495 -->
# OptionStrip

Ряд параметров окна, каждый -- короткая метка в скобках, которая подсвечена, пока параметр включён, и
переключается щелчком, как у редактора и просмотрщика на нижней рамке: `═[↩]═[¶]═`. Каждый элемент -- команда:
подсвечен ли он, определяет ответ `checks` этой команды, а затемнён ли -- её `enables`, так что полоса и меню никогда
не расходятся.

![Окно с полосой параметров на нижней рамке, «Wrap» подсвечен, а «Hidden» нет](../../en/widgets/shots/option-strip.svg)

## В разметке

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

Элементы -- это `OptionItem`, чьи метки -- вызываемые объекты, поэтому они задаются из написанной вручную половины,
после конструктора: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`.

## На Python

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

Полоса рисует только свои элементы и ничего между ними, так что на рамке сквозь неё видна линия самой рамки. Она
берёт цвета того, в чём стоит; в таблице стилей библиотеки нет правила, отличающего подсвеченный элемент от
остальных, поэтому задайте его там, где она стоит:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (клавиша окна) и щелчок по `[Wrap]` запускают одну и ту же команду, и полоса подсвечивается по тому же ответу;
ничего сообщать ей не нужно.

## Свойства

| Свойство | По умолчанию | Что это |
|---|---|---|
| `items` | `()` | Элементы `OptionItem`, слева направо. Заменяются, никогда не изменяются на месте. |
| `target` | `None` | Чьи это параметры: виджет, от которого стартует команда щелчка и чьи `checks` и `enables` отвечают. |
| `room` | `0` | Сколько есть столбцов; элементы, которые вышли бы за них, не показываются, начиная с последнего. |
| `used_width` | вычисляемое | Сколько занимают показанные элементы, чтобы привязать к этому `width`. |

`OptionItem(command, label, lit=None, tooltip=None)`:

| Поле | Что это |
|---|---|
| `command` | Команда, которую запускает щелчок, класс или экземпляр. |
| `label` | Вызываемый объект, дающий текст между скобками; `""` пока не показывает элемент. |
| `lit` | Вызываемый объект, заменяющий `checks` команды: подсветка для значения, а не для переключателя. |
| `tooltip` | Вызываемый объект, говорящий, что это за элемент; после него добавляется клавиша, назначенная его команде. |

`option_label(word, (unicode, nerd), glyphs)` выбирает символ, который может нарисовать уровень глифов терминала,
иначе слово. Часть `::item` принимает состояния `:checked` (включён) и `:disabled` (его команду нельзя выполнить).

## См. также

- [`OptionStrip` в справочнике по библиотеке](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), на рамке которого она обычно стоит
- [События, команды и клавиши](../05-events-commands-keys.md) -- о `checks` и `enables`
