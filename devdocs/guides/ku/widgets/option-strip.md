<!-- source: 0c7682ce2495 -->
# OptionStrip

Rêzeke vebijarkên paceyekê, her yek etîketeke kurt di nav kevanekan de, dema vekirî ye ronî dibe û bi tikandinekê tê guhertin, wek yên edîtor û nîşanderê li ser çarçoveya wan a jêrîn: `═[↩]═[¶]═`. Her hêman fermanek e: gelo ronî ye, bersiva `checks`-a fermanê ye, gelo gewr e, ya `enables`-a wê ye, ji ber vê yekê rêz û menu qet nikarin li hev nekin.

![Paceyek bi rêzeke vebijarkan li ser çarçoveya xwe ya jêrîn, Wrap ronî ye û Hidden ne](../../en/widgets/shots/option-strip.svg)

## Di nîşankirinê de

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

Hêman `OptionItem` in, ku etîketên wan callable (fonksiyonên bangkirinê) ne, ji ber vê yekê ew ji nîvê bi destan nivîsandî têne dayîn, piştî constructor-ê: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`.

## Di Python-ê de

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

Rêz tenê hêmanên xwe xêz dike, tiştekî di navbera wan de na, ji ber vê yekê li ser çarçoveyekê xeta çarçoveyê bi xwe xuya dike. Ew rengên tiştê ku tê de rûdine digire; pelê şêwazan ê pirtûkxaneyê qaîdeyeke ku hêmaneke ronî ji yên din cuda dike tune, ji ber vê yekê li cihê ku ew rûdine yekê bide wê:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (bişkojka paceyê) û tikandinek li ser `[Wrap]` heman fermanê dixebitînin, û rêz ji heman bersivê ronî dibe; ne pêwîst e tiştek jê re bêje.

## Taybetmendî

| Taybetmendî | Pêşdanasîn | Çi ye |
|---|---|---|
| `items` | `()` | `OptionItem`, ji çepê ber bi rastê. Têne guhertin bi yekî nû, qet di cih de nayên guhertin. |
| `target` | `None` | Vebijark yên kê ne: widgeta ku fermana tikandinekê jê dest pê dike, û `checks` û `enables`-a wê bersiv didin. |
| `room` | `0` | Stûnên ku hene; hêmanên ku wê derbas bikin têne derxistin, ya dawî pêşî. |
| `used_width` | hesabkirî | Tiştê ku hêmanên nîşandayî digirin, da ku `width` pê ve were girêdan. |

`OptionItem(command, label, lit=None, tooltip=None)`:

| Qad | Çi ye |
|---|---|
| `command` | Fermana ku tikandinek dixebitîne, class-ek an mînakek. |
| `label` | Callable-ek ku nivîsa di navbera kevanekan de dide; `""` hêmanê ji bo niha derdixe. |
| `lit` | Callable-ek ku li şûna `checks`-a fermanê derbas dibe: ji bo nirxekê ronî ye, ne ji bo guhêrbarekê. |
| `tooltip` | Callable-ek ku dibêje hêman çi ye; bişkojka ku bi fermana wê ve girêdayî ye li pey wê tê zêde kirin. |

`option_label(word, (unicode, nerd), glyphs)` sembolekê hildibijêre ku asta glyph-ên termînalê dikare xêz bike, an na peyvê. Beşa `::item` rewşên `:checked` (vekirî) û `:disabled` (fermana wê nikare bixebite) digire.

## Binêre jî

- [`OptionStrip` di referansa pirtûkxaneyê de](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), ku ew bi gelemperî li ser çarçoveya wê rûdine
- [Bûyer, ferman û bişkojk](../05-events-commands-keys.md) ji bo `checks` û `enables`
