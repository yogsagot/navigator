<!-- source: 0c7682ce2495 -->
# OptionStrip

Ред опција једног прозора, свака кратка ознака у заградама, осветљена док је укључена и пребацивана кликом, као што
то имају уређивач и прегледач на свом доњем оквиру: `═[↩]═[¶]═`. Свака ставка је наредба: да ли је осветљена
одговара `checks` наредбе, а да ли је засивљена њен `enables`, па се трака и менији никада не могу разилазити.

![Прозор са траком опција на доњем оквиру, Wrap осветљено, а Hidden не](../../en/widgets/shots/option-strip.svg)

## У означавању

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

Ставке су `OptionItem`, чије су ознаке позивни објекти (callable), па се дају из ручно писане половине, после
конструктора: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`.

## У Python-у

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

Трака исцртава само своје ставке, ништа између њих, па се на оквиру види сопствена линија оквира. Узима боје онога
у чему стоји; табела стилова библиотеке нема правило које осветљену ставку разликује од осталих, па јој га дајте тамо
где стоји:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (тастер прозора) и клик на `[Wrap]` покрећу исту наредбу, а трака се осветљава према истом одговору; ништа не
мора да јој то каже.

## Својства

| Својство | Подразумевано | Шта је |
|---|---|---|
| `items` | `()` | Записи `OptionItem`, слева надесно. Замењују се, никада се не мењају на месту. |
| `target` | `None` | Чије су то опције: виџет од кога креће наредба клика и чији `checks` и `enables` одговарају. |
| `room` | `0` | Колико колона постоји; ставке које би то прешле се изостављају, почев од последње. |
| `used_width` | израчунато | Колико заузимају приказане ставке, да би се `width` могао везати за то. |

`OptionItem(command, label, lit=None, tooltip=None)`:

| Поље | Шта је |
|---|---|
| `command` | Наредба коју клик покреће, класа или примерак. |
| `label` | Позивни објекат који даје текст између заграда; `""` засад изоставља ставку. |
| `lit` | Позивни објекат који замењује `checks` наредбе: осветљено за вредност, а не за прекидач. |
| `tooltip` | Позивни објекат који каже шта је ставка; после тога се додаје тастер везан за њену наредбу. |

`option_label(word, (unicode, nerd), glyphs)` бира симбол који ниво глифова терминала уме да нацрта, иначе реч. Део
`::item` прихвата стања `:checked` (укључено) и `:disabled` (њена наредба се не може покренути).

## Видети такође

- [`OptionStrip` у референтном приручнику библиотеке](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), на чијем оквиру обично стоји
- [Догађаји, наредбе и тастери](../05-events-commands-keys.md) за `checks` и `enables`
