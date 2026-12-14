<!-- source: 0c7682ce2495 -->
# OptionStrip

Hilera ng mga opsyon ng window, bawat isa ay maikling label sa loob ng mga bracket, nakasindi habang naka-on at
pinapalitan ng isang click, gaya ng sa editor at viewer sa ibabang frame nila: `═[↩]═[¶]═`. Isang utos ang bawat item:
kung nakasindi ito ay ang sagot ng `checks` ng utos, kung naka-disable (kulay-abo) ito ay ang sa `enables` nito, kaya
hindi kailanman magkakasalungat ang strip at ang mga menu.

![Window na may option strip sa ibabang frame nito, nakasindi ang Wrap at hindi ang Hidden](../../en/widgets/shots/option-strip.svg)

## Sa markup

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

Mga `OptionItem` ang mga item, na mga callable ang label, kaya ibinibigay ang mga ito mula sa kalahating sinulat ng
kamay, pagkatapos ng constructor: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`.

## Sa Python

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

Ang mga item lamang nito ang iginuguhit ng strip, walang anuman sa pagitan nila, kaya sa isang frame ay sumisilip ang
sariling linya ng frame. Kinukuha nito ang mga kulay ng kinalalagyan nito; walang rule ang stylesheet ng library na
nagpapaiba sa nakasinding item mula sa iba, kaya bigyan ito ng isa kung saan ito nakalagay:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Iisang utos ang pinapatakbo ng Ctrl+W (ang key ng window) at ng click sa `[Wrap]`, at sumisindi ang strip mula sa
parehong sagot; walang kailangang magsabi rito.

## Mga property

| Property | Default | Ano ito |
|---|---|---|
| `items` | `()` | Ang mga `OptionItem`, mula kaliwa pakanan. Pinapalitan, hindi kailanman binabago sa lugar. |
| `target` | `None` | Kanino ang mga opsyon: ang widget na pinagsisimulan ng utos ng click, at ang sumasagot sa `checks` at `enables`. |
| `room` | `0` | Ang mga column na mayroon; iniiwan ang mga item na lalampas dito, ang huli ang una. |
| `used_width` | computed | Ang kinukuha ng mga ipinapakitang item, para i-bind dito ang `width`. |

Isang `OptionItem(command, label, lit=None, tooltip=None)`:

| Field | Ano ito |
|---|---|
| `command` | Ang utos na pinapatakbo ng click, isang class o isang instance. |
| `label` | Callable na nagbibigay ng teksto sa pagitan ng mga bracket; iniiwan muna ng `""` ang item. |
| `lit` | Callable na nag-o-override sa `checks` ng utos: nakasindi para sa isang value sa halip na switch. |
| `tooltip` | Callable na nagbibigay kung ano ang item; idinadagdag pagkatapos nito ang key na naka-bind sa utos nito. |

Pumipili ang `option_label(word, (unicode, nerd), glyphs)` ng simbolong kayang iguhit ng glyph tier ng terminal, kung
hindi ay ang salita. Tinatanggap ng part na `::item` ang mga state na `:checked` (naka-on) at `:disabled` (hindi
mapatakbo ang utos nito).

## Tingnan din

- [`OptionStrip` sa sanggunian ng library](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), na kadalasang kinalalagyan ng frame nito
- [Mga event, utos at key](../05-events-commands-keys.md) para sa `checks` at `enables`
