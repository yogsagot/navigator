<!-- source: 0c7682ce2495 -->
# OptionStrip

Терезе опцияларының қатары, әрқайсысы жақшадағы қысқа белгі, қосулы кезде жарықтанады және шерту арқылы
ауыстырылады, редактор мен қарау құралының төменгі жақтауындағыдай: `═[↩]═[¶]═`. Әр элемент -- пәрмен: оның
жарықтанғаны -- пәрменнің `checks` жауабы, сұр болғаны -- оның `enables` жауабы, сондықтан жолақ пен мәзірлер
ешқашан бір-біріне қайшы келмейді.

![Төменгі жақтауында опциялар жолағы бар терезе, Wrap жарықтанған, Hidden жарықтанбаған](../../en/widgets/shots/option-strip.svg)

## Белгілеуде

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

Элементтер -- белгілері шақырылатын объектілер (callable) болатын `OptionItem`-дер, сондықтан олар қолмен жазылған
жартысынан, конструктордан кейін беріледі: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`.

## Python-да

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

Жолақ тек өз элементтерін сызады, олардың арасында ештеңе сызбайды, сондықтан жақтауда жақтаудың өз сызығы
көрініп тұрады. Ол өзі тұрған жердің түстерін алады; кітапхананың стильдер кестесінде жарықтанған элементті
қалғандарынан ажырататын ереже жоқ, сондықтан ол тұрған жерде оған ереже беріңіз:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (терезенің пернесі) мен `[Wrap]`-ты шерту бір пәрменді іске қосады, ал жолақ сол жауаптан жарықтанады; оған
ештеңе айтудың қажеті жоқ.

## Қасиеттер

| Қасиет | Әдепкі | Бұл не |
|---|---|---|
| `items` | `()` | `OptionItem`-дер, солдан оңға. Ауыстырылады, ешқашан орнында өзгертілмейді. |
| `target` | `None` | Опциялар кімдікі: шерту пәрмені басталатын виджет және оның `checks` пен `enables` жауаптары. |
| `room` | `0` | Бар бағандар; оған сыймайтын элементтер алынып тасталады, соңғысынан бастап. |
| `used_width` | есептелетін | Көрсетілген элементтердің алатын орны, `width` оған байлануы үшін. |

`OptionItem(command, label, lit=None, tooltip=None)`:

| Өріс | Бұл не |
|---|---|
| `command` | Шерту іске қосатын пәрмен, класс немесе дана. |
| `label` | Жақшалардың арасындағы мәтінді беретін шақырылатын объект; `""` элементті әзірге алып тастайды. |
| `lit` | Пәрменнің `checks`-ін алмастыратын шақырылатын объект: ауыстырғыш үшін емес, мән үшін жарықтану. |
| `tooltip` | Элементтің не екенін беретін шақырылатын объект; оның пәрменіне тағайындалған перне одан кейін қосылады. |

`option_label(word, (unicode, nerd), glyphs)` терминалдың глиф деңгейі сыза алатын символды, әйтпесе сөзді
таңдайды. `::item` бөлігі `:checked` (қосулы) және `:disabled` (оның пәрменін іске қосу мүмкін емес) күйлерін
қабылдайды.

## Сондай-ақ қараңыз

- [`OptionStrip` кітапхана анықтамалығында](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), ол әдетте соның жақтауында тұрады
- `checks` және `enables` туралы: [Оқиғалар, пәрмендер және пернелер](../05-events-commands-keys.md)
