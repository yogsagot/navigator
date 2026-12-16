<!-- source: 0c7682ce2495 -->
# OptionStrip

Ред опции на прозорецот, секоја кратка ознака во загради, осветлена додека е вклучена и префрлена со клик, како што се оние на уредувачот и прегледувачот на нивната долна рамка: `═[↩]═[¶]═`. Секоја ставка е команда: дали е осветлена е одговорот `checks` на командата, дали е оневозможена (сива) нејзиниот `enables`, па лентата и менијата никогаш не можат да се разминат.

![Прозорец со лента со опции на долната рамка, Wrap осветлено, а Hidden не](../../en/widgets/shots/option-strip.svg)

## Во јазикот за означување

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

Ставките се `OptionItem`, чии ознаки се повикувачки објекти (callable), па се даваат од рачно напишаната половина, по конструкторот: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`.

## Во Python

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

Лентата ги исцртува само своите ставки, ништо меѓу нив, па на рамка се гледа линијата на самата рамка. Ги зема боите на она во што стои; листот со стилови на библиотеката нема правило што ја разликува осветлената ставка од останатите, па дајте ѝ едно таму каде што стои:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (тастерот на прозорецот) и клик на `[Wrap]` ја извршуваат истата команда, а лентата се осветлува од истиот одговор; ништо не мора да ѝ кажува.

## Својства

| Својство | Основно | Што е |
|---|---|---|
| `items` | `()` | `OptionItem`, од лево кон десно. Се заменува, никогаш не се менува на место. |
| `target` | `None` | Чии опции се: виџетот од кој тргнува командата на кликот и чии `checks` и `enables` одговараат. |
| `room` | `0` | Колоните што ги има; ставките што би ги надминале се изоставаат, последната прва. |
| `used_width` | пресметано | Колку зафаќаат прикажаните ставки, за да се врзе `width` за тоа. |

`OptionItem(command, label, lit=None, tooltip=None)`:

| Поле | Што е |
|---|---|
| `command` | Командата што ја извршува кликот, класа или инстанца. |
| `label` | Повикувачки објект што го дава текстот меѓу заградите; `""` ја изоставува ставката засега. |
| `lit` | Повикувачки објект што го заменува `checks` на командата: осветлена за вредност наместо за прекинувач. |
| `tooltip` | Повикувачки објект што кажува што е ставката; тастерот врзан за нејзината команда се додава по него. |

`option_label(word, (unicode, nerd), glyphs)` избира симбол што нивото на глифови на терминалот може да го нацрта, инаку зборот. Делот `::item` ги прима состојбите `:checked` (вклучено) и `:disabled` (неговата команда не може да се изврши).

## Видете исто така

- [`OptionStrip` во референцата за библиотеката](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), на чија рамка обично стои
- [Настани, команди и тастери](../05-events-commands-keys.md) за `checks` и `enables`
