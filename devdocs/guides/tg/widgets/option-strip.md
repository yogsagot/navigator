<!-- source: 0c7682ce2495 -->
# OptionStrip

Қатори имконоти тиреза, ҳар кадом нишонаи кӯтоҳ дар қавсҳо, ки ҳангоми фаъол буданаш равшан аст ва бо зер кардан
иваз мешавад, чунон ки дар чаҳорчӯбаи поёнии муҳаррир ва намоишгар ҳаст: `═[↩]═[¶]═`. Ҳар банд фармон аст: оё он
равшан аст, ҷавоби `checks`-и фармон аст, оё хокистарранг аст, ҷавоби `enables`-и он, бинобар ин навор ва менюҳо ҳеҷ
гоҳ бо ҳам ихтилоф карда наметавонанд.

![Тиреза бо навори имконот дар чаҳорчӯбаи поёниаш, Wrap равшан ва Hidden не](../../en/widgets/shots/option-strip.svg)

## Дар нишонагузорӣ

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

Бандҳо `OptionItem`-ҳо мебошанд, ки нишонаҳояшон объектҳои даъватшаванда (callable) ҳастанд, бинобар ин онҳо аз нимаи
дастнавис, пас аз конструктор, дода мешаванд: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`.

## Дар Python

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

Навор танҳо бандҳои худро мекашад, на чизеро дар байни онҳо, бинобар ин дар чаҳорчӯба хати худи чаҳорчӯба аз байн
намоён мешавад. Он рангҳои он чизеро мегирад, ки дар он ҷой дорад; ҷадвали услубҳои китобхона қоидае надорад, ки банди
равшанро аз боқимонда фарқ кунонад, бинобар ин дар ҷое, ки навор ҷой дорад, ба он қоида диҳед:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (тугмаи тиреза) ва зер кардан дар `[Wrap]` ҳамон як фармонро иҷро мекунанд, ва навор аз ҳамон ҷавоб равшан
мешавад; ба он чизе гуфтан лозим нест.

## Хосиятҳо

| Хосият | Пешфарз | Чист |
|---|---|---|
| `items` | `()` | `OptionItem`-ҳо, аз чап ба рост. Иваз карда мешаванд, ҳеҷ гоҳ дар ҷояшон тағйир дода намешаванд. |
| `target` | `None` | Имконот аз они кист: виҷете, ки фармони зер кардан аз он оғоз мешавад ва `checks` ва `enables`-и он ҷавоб медиҳанд. |
| `room` | `0` | Сутунҳои мавҷуда; бандҳое, ки аз он мегузаранд, хориҷ карда мешаванд, аз охир сар карда. |
| `used_width` | ҳисобшаванда | Он чи бандҳои нишондодашуда мегиранд, барои пайвастани `width` ба он. |

`OptionItem(command, label, lit=None, tooltip=None)`:

| Майдон | Чист |
|---|---|
| `command` | Фармоне, ки зер кардан иҷро мекунад, синф ё намуна. |
| `label` | Объекти даъватшаванда, ки матни байни қавсҳоро медиҳад; `""` бандро ҳоло хориҷ мекунад. |
| `lit` | Объекти даъватшаванда, ки `checks`-и фармонро иваз мекунад: барои қимат равшан, на барои калиди фаъолу хомӯш. |
| `tooltip` | Объекти даъватшаванда, ки мегӯяд банд чист; тугмаи ба фармонаш пайвастшуда пас аз он илова мешавад. |

`option_label(word, (unicode, nerd), glyphs)` рамзеро интихоб мекунад, ки сатҳи глифҳои терминал кашида метавонад,
вагарна калимаро. Қисми `::item` ҳолатҳои `:checked` (фаъол) ва `:disabled` (фармонаш иҷро шуда наметавонад)-ро
мегирад.

## Инчунин нигаред

- [`OptionStrip` дар маълумотномаи китобхона](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), ки навор одатан дар чаҳорчӯбаи он ҷой дорад
- [Ҳодисаҳо, фармонҳо ва тугмаҳо](../05-events-commands-keys.md) барои `checks` ва `enables`
