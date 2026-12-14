<!-- source: 0c7682ce2495 -->
# OptionStrip

Ред с опциите на прозорец, всяка кратък етикет в скоби, светнал, докато е включен, и превключван с щракване, както
тези на редактора и прегледа на долната им рамка: `═[↩]═[¶]═`. Всеки елемент е команда: дали свети, е отговорът
на `checks` на командата, а дали е неактивен (сив) — на `enables`, така че лентата и менютата никога не могат да се
разминат.

![Прозорец с лента с опции на долната рамка, Wrap свети, а Hidden — не](../../en/widgets/shots/option-strip.svg)

## В маркирането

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

Елементите са `OptionItem`, чиито етикети са извикваеми обекти, затова се задават от ръчно написаната половина, след
конструктора: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`.

## В Python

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

Лентата изрисува само елементите си, нищо между тях, така че върху рамка се вижда собствената линия на рамката. Тя
взема цветовете на това, в което стои; стиловият лист на библиотеката няма правило, което да отличава светнал
елемент от останалите, затова му задайте такова там, където стои:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (клавишът на прозореца) и щракване върху `[Wrap]` изпълняват една и съща команда, а лентата светва според
същия отговор; не е нужно нищо да ѝ казва.

## Свойства

| Свойство | По подразбиране | Какво е |
|---|---|---|
| `items` | `()` | Елементите `OptionItem`, отляво надясно. Заменят се, никога не се променят на място. |
| `target` | `None` | Чии опции са: уиджетът, от който тръгва командата на щракването и чиито `checks` и `enables` отговарят. |
| `room` | `0` | Колоните, които има; елементите, които биха го надхвърлили, се пропускат, като се започва от последния. |
| `used_width` | изчислявана | Колко заемат показаните елементи, за да се обвърже `width` с това. |

`OptionItem(command, label, lit=None, tooltip=None)`:

| Поле | Какво е |
|---|---|
| `command` | Командата, която изпълнява щракването, клас или инстанция. |
| `label` | Извикваем обект, който дава текста между скобите; `""` засега пропуска елемента. |
| `lit` | Извикваем обект, който замества `checks` на командата: светва за стойност, а не за превключвател. |
| `tooltip` | Извикваем обект, който дава какво е елементът; клавишът, свързан с командата му, се добавя след това. |

`option_label(word, (unicode, nerd), glyphs)` избира символ, който нивото на глифовете на терминала може да изрисува,
иначе думата. Частта `::item` приема състоянията `:checked` (включен) и `:disabled` (командата му не може да се
изпълни).

## Вижте също

- [`OptionStrip` в справочника на библиотеката](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), на чиято рамка обикновено стои
- [Събития, команди и клавиши](../05-events-commands-keys.md) за `checks` и `enables`
