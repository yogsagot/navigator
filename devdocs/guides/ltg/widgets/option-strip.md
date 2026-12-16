<!-- source: 0c7682ce2495 -->
# OptionStrip

Lūga opceju rinda, kotra opceja ir eiss paraksts kvadratiekovuos, izgaismuots, kamār jei ir īslāgta, i puorslēgts ar
klikšķi, kai redaktoram i skotuojam jūs apakšejā ruomī: `═[↩]═[¶]═`. Kotrs elements ir komanda: voi tys ir izgaismuots,
nūsoka komandys `checks` atbiļde, voi palāks, juos `enables`, tuopēc jūsla i izvieļnis nikod navar ruodeit dažaidi.

![Lūgs ar opceju jūslu apakšejā ruomī, Wrap izgaismuots, Hidden na](../../en/widgets/shots/option-strip.svg)

## Īzeimēšonā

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

Elementi ir `OptionItem`, kurim paraksti ir izsaucamys funkcejis, tuopēc jūs dūd nu ar rūku raksteituos pusis piec
konstruktora: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`.

## Python kodā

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

Jūsla zeimej viņ sovus elementus, nikuo storp jim, tuopēc ruomī cauri radzama juo pošys leineja. Jei jam kruosys
nu tuo, kurā jei atsarūn; bibliotekys stilu lopā nav nūteikuma, kas izgaismuotu elementu atškir nu puorejim, tuopēc dūdit
jai taidu tur, kur jei atsarūn:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (lūga tausteņs) i klikšķs iz `[Wrap]` palaiž vīnu i tū pošu komandu, i jūsla izgaismojās nu tuos pošys
atbiļdis; nikam jai nav juosoka.

## Eipašeibys

| Eipašeiba | Nūklusiejums | Kas tys ir |
|---|---|---|
| `items` | `()` | `OptionItem` elementi nu kreisuos iz lobū. Aizstuoti, nikod namaineiti iz vītys. |
| `target` | `None` | Kuram pīdar opcejis: lūgreiks, nu kura suocās klikšķa komanda i kura `checks` i `enables` atbiļd. |
| `room` | `0` | Kolonys, kurys ir pīejamys; elementi, kas tuos puorsnāgtu, teik izlaisti, pādejais pyrmais. |
| `used_width` | aprēķinuota | Cik aizjam ruodeitī elementi, kab pi tuo pīsaisteitu `width`. |

`OptionItem(command, label, lit=None, tooltip=None)`:

| Lauks | Kas tys ir |
|---|---|
| `command` | Komanda, kū palaiž klikšķs, klase voi instance. |
| `label` | Izsaucama funkceja, kas dūd tekstu storp kvadratiekovom; `""` elementu pagaidom izlaiž. |
| `lit` | Izsaucama funkceja, kas aizstuoj komandys `checks`: izgaismuots kaidai vierteibai, na puorslēdzējam. |
| `tooltip` | Izsaucama funkceja, kas dūd, kas ir elements; piec tuo teik pīlykts juo komandai pīsaisteitais tausteņs. |

`option_label(word, (unicode, nerd), glyphs)` izvielej simbolu, kū terminala glifu leimiņs var uzzeimēt, cytaiž vuordu.
Daļa `::item` pījam stuovūkļus `:checked` (īslāgts) i `:disabled` (juo komandu navar palaist).

## Verīs ari

- [`OptionStrip` bibliotekys rūkysgruomotā](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), kura ruomī jei parostai atsarūn
- [Nūtykumi, komandys i tausteni](../05-events-commands-keys.md) par `checks` i `enables`
