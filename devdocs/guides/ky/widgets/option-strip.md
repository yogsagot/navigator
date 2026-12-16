<!-- source: 0c7682ce2495 -->
# OptionStrip

Терезенин параметрлеринин катары: ар бири кашаа ичиндеги кыска белги, күйгүзүлгөндө жарык болот жана чыкылдатуу менен которулат, редактордун жана көрүүчүнүн астыңкы алкагындагыдай: `═[↩]═[¶]═`. Ар бир пункт -- буйрук: анын жарык болушу буйруктун `checks` жообу, боз болушу анын `enables` жообу, ошондуктан тилке менен менюлар эч качан бири-бирине каршы келбейт.

![Астыңкы алкагында параметрлер тилкеси бар терезе: Wrap жарык, Hidden жарык эмес](../../en/widgets/shots/option-strip.svg)

## Белгилөөдө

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

Пункттар -- `OptionItem` жазуулары, алардын белгилери чакырылуучу (callable) объекттер, ошондуктан алар кол менен жазылган жарымдан, конструктордон кийин берилет: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`.

## Python'до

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

Тилке өз пункттарын гана тартат, алардын ортосунда эч нерсе тартпайт, ошондуктан алкакта алкактын өз сызыгы көрүнүп турат. Ал өзү турган нерсенин түстөрүн алат; китепкананын стилдер таблицасында жарык пунктту калгандарынан айырмалаган эреже жок, ошондуктан ал турган жерде ага эреже бериңиз:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (терезенин баскычы) жана `[Wrap]` боюнча чыкылдатуу бир эле буйрукту иштетет, ал эми тилке ошол эле жооптон жарык болот; ага эч нерсе айтуунун кереги жок.

## Касиеттер

| Касиет | Демейки | Эмне |
|---|---|---|
| `items` | `()` | `OptionItem` жазуулары, солдон оңго. Алмаштырылат, эч качан ордунда өзгөртүлбөйт. |
| `target` | `None` | Параметрлер кимдики: чыкылдатуунун буйругу баштала турган виджет, анын `checks` жана `enables` жооп берет. |
| `room` | `0` | Канча мамыча бар; андан ашып кете турган пункттар чыгарылып калат, акыркысы биринчи. |
| `used_width` | эсептелет | Көрсөтүлгөн пункттар ээлеген орун, `width` ага байланыштырылышы үчүн. |

`OptionItem(command, label, lit=None, tooltip=None)`:

| Талаа | Эмне |
|---|---|
| `command` | Чыкылдатуу иштеткен буйрук, класс же нуска. |
| `label` | Кашаалардын ортосундагы текстти берген чакырылуучу объект; `""` пунктту азырынча чыгарып салат. |
| `lit` | Буйруктун `checks` жообун алмаштырган чакырылуучу объект: которгуч үчүн эмес, маани үчүн жарык болот. |
| `tooltip` | Пункт эмне экенин берген чакырылуучу объект; анын буйругуна байланган баскыч андан кийин кошулат. |

`option_label(word, (unicode, nerd), glyphs)` терминалдын глиф деңгээли тарта ала турган символду тандайт, болбосо сөздү. `::item` бөлүгү `:checked` (күйгүзүлгөн) жана `:disabled` (анын буйругу иштей албайт) абалдарын алат.

## Ошондой эле караңыз

- [`OptionStrip` китепкананын маалымдамасында](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), ал адатта анын алкагында турат
- `checks` жана `enables` үчүн [Окуялар, буйруктар жана баскычтар](../05-events-commands-keys.md)
