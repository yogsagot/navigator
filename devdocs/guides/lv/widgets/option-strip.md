<!-- source: 0c7682ce2495 -->
# OptionStrip

Loga opciju rinda, katra īss paraksts kvadrātiekavās, izgaismots, kamēr tā ir ieslēgta, un pārslēgts ar klikšķi,
kā redaktora un skatītāja opcijas to apakšējā rāmī: `═[↩]═[¶]═`. Katrs vienums ir komanda: vai tas ir izgaismots, ir
komandas `checks` atbilde, vai tas ir pelēkots, ir tās `enables` atbilde, tāpēc josla un izvēlnes nekad nevar
nesaskanēt.

![Logs ar opciju joslu apakšējā rāmī, Wrap izgaismots un Hidden ne](../../en/widgets/shots/option-strip.svg)

## Iezīmēšanā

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

Vienumi ir `OptionItem`, kuru paraksti ir izsaucami objekti, tāpēc tos dod no ar roku rakstītās puses pēc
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

Josla zīmē tikai savus vienumus, neko starp tiem, tāpēc rāmī cauri redzama paša rāmja līnija. Tā ņem krāsas no tā,
kurā tā atrodas; bibliotēkas stila lapā nav likuma, kas izgaismotu vienumu atšķirtu no pārējiem, tāpēc dodiet to
tur, kur tā atrodas:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (loga taustiņš) un klikšķis uz `[Wrap]` palaiž to pašu komandu, un josla izgaismojas no tās pašas atbildes;
nekam tai tas nav jāpasaka.

## Īpašības

| Īpašība | Noklusējums | Kas tā ir |
|---|---|---|
| `items` | `()` | `OptionItem` no kreisās uz labo. Aizstāti, nekad mainīti uz vietas. |
| `target` | `None` | Kam pieder opcijas: logrīks, no kura sākas klikšķa komanda un kura `checks` un `enables` atbild. |
| `room` | `0` | Pieejamās kolonnas; vienumi, kas tās pārsniegtu, tiek izlaisti, pēdējais pirmais. |
| `used_width` | aprēķināta | Ko aizņem parādītie vienumi, lai tam piesaistītu `width`. |

`OptionItem(command, label, lit=None, tooltip=None)`:

| Lauks | Kas tas ir |
|---|---|
| `command` | Komanda, ko palaiž klikšķis, klase vai instance. |
| `label` | Izsaucams objekts, kas dod tekstu starp kvadrātiekavām; `""` pagaidām izlaiž vienumu. |
| `lit` | Izsaucams objekts, kas aizstāj komandas `checks`: izgaismots vērtībai, nevis slēdzim. |
| `tooltip` | Izsaucams objekts, kas pasaka, kas ir vienums; aiz tā pievieno taustiņu, kas piesaistīts tā komandai. |

`option_label(word, (unicode, nerd), glyphs)` izvēlas simbolu, ko termināļa glifu līmenis var uzzīmēt, citādi vārdu.
Daļa `::item` pieņem stāvokļus `:checked` (ieslēgts) un `:disabled` (tā komandu nevar palaist).

## Skatīt arī

- [`OptionStrip` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), kura rāmī tā parasti atrodas
- [Notikumi, komandas un taustiņi](../05-events-commands-keys.md) par `checks` un `enables`
