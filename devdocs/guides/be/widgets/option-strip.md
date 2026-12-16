<!-- source: 0c7682ce2495 -->
# OptionStrip

Рад опцый акна, кожная — кароткая метка ў дужках, падсвечаная, пакуль яна ўключаная, і пераключаная пстрычкай, як у
рэдактара і праглядальніка на ніжнім краі рамкі: `═[↩]═[¶]═`. Кожны элемент — гэта каманда: ці падсвечаны ён,
вызначае адказ `checks` каманды, ці неактыўны ён — яе `enables`, таму палоска і меню ніколі не могуць разысціся.

![Акно з палоскай опцый на ніжнім краі рамкі, Wrap падсвечана, Hidden — не](../../en/widgets/shots/option-strip.svg)

## У разметцы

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

Элементы — гэта `OptionItem`, меткі якіх — выклікальныя аб'екты, таму яны задаюцца з напісанай уручную паловы, пасля
канструктара: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`.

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

Палоска малюе толькі свае элементы і нічога паміж імі, таму на рамцы праз яе праглядае ўласная лінія рамкі. Яна
бярэ колеры таго, у чым стаіць; у табліцы стыляў бібліятэкі няма правіла, якое адрознівала б падсвечаны элемент ад
астатніх, таму дайце яго там, дзе яна стаіць:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (клавіша акна) і пстрычка па `[Wrap]` выконваюць адну і тую ж каманду, і палоска падсвечваецца паводле таго
ж адказу; паведамляць ёй нічога не трэба.

## Уласцівасці

| Уласцівасць | Па змаўчанні | Што гэта |
|---|---|---|
| `items` | `()` | Элементы `OptionItem`, злева направа. Замяняюцца, ніколі не змяняюцца на месцы. |
| `target` | `None` | Чые гэта опцыі: віджэт, ад якога пачынаецца каманда пстрычкі і чые `checks` і `enables` адказваюць. |
| `room` | `0` | Колькі ёсць слупкоў; элементы, якія выйшлі б за іх, не паказваюцца, пачынаючы з апошняга. |
| `used_width` | вылічальнае | Колькі займаюць паказаныя элементы, каб прывязаць да гэтага `width`. |

`OptionItem(command, label, lit=None, tooltip=None)`:

| Поле | Што гэта |
|---|---|
| `command` | Каманда, якую выконвае пстрычка, клас або экзэмпляр. |
| `label` | Выклікальны аб'ект, які дае тэкст паміж дужкамі; `""` пакуль не паказвае элемент. |
| `lit` | Выклікальны аб'ект, які перавызначае `checks` каманды: падсвечванне для значэння, а не для пераключэння. |
| `tooltip` | Выклікальны аб'ект, які кажа, што гэта за элемент; пасля яго дадаецца клавіша, прывязаная да яго каманды. |

`option_label(word, (unicode, nerd), glyphs)` выбірае сімвал, які можа намаляваць узровень гліфаў тэрмінала, інакш
слова. Частка `::item` прымае станы `:checked` (уключана) і `:disabled` (яго каманду нельга выканаць).

## Глядзіце таксама

- [`OptionStrip` у даведніку па бібліятэцы](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), на рамцы якога яна звычайна стаіць
- [Падзеі, каманды і клавішы](../05-events-commands-keys.md) пра `checks` і `enables`
