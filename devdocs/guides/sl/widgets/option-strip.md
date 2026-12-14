<!-- source: 0c7682ce2495 -->
# OptionStrip

Vrsta možnosti okna, vsaka s kratkim napisom v oglatih oklepajih, osvetljena, dokler je vklopljena, in preklopljena s
klikom, kot so na spodnjem robu okvirja urejevalnika in pregledovalnika: `═[↩]═[¶]═`. Vsaka postavka je ukaz: ali
je osvetljena, je odgovor ukaza `checks`, ali je zatemnjena, njegov `enables`, zato se vrstica in meniji nikoli ne
moreta razhajati.

![Okno z vrstico možnosti na spodnjem robu okvirja, Wrap je osvetljen, Hidden ne](../../en/widgets/shots/option-strip.svg)

## V oznakah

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

Postavke so `OptionItem`, katerih napisi so klicljivi objekti, zato jih podate iz ročno napisane polovice, po
konstruktorju: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`.

## V Pythonu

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

Vrstica izriše samo svoje postavke, nič med njimi, zato se na okvirju vidi lastna črta okvirja. Prevzame barve tega,
v čemer stoji; slogovna datoteka knjižnice nima pravila, ki bi osvetljeno postavko ločilo od ostalih, zato ji ga
dajte tam, kjer stoji:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (tipka okna) in klik na `[Wrap]` zaženeta isti ukaz, vrstica pa se osvetli iz istega odgovora; nič ji tega
ni treba povedati.

## Lastnosti

| Lastnost | Privzeto | Kaj je |
|---|---|---|
| `items` | `()` | Postavke `OptionItem`, od leve proti desni. Zamenjajte jih, nikoli jih ne spreminjajte na mestu. |
| `target` | `None` | Čigave možnosti so: gradnik, od katerega se začne ukaz klika in čigava `checks` in `enables` odgovarjata. |
| `room` | `0` | Koliko stolpcev je na voljo; postavke, ki bi to presegle, so izpuščene, najprej zadnja. |
| `used_width` | izračunano | Koliko zavzamejo prikazane postavke, da lahko nanj vežete `width`. |

`OptionItem(command, label, lit=None, tooltip=None)`:

| Polje | Kaj je |
|---|---|
| `command` | Ukaz, ki ga zažene klik, razred ali primerek. |
| `label` | Klicljiv objekt, ki vrne besedilo med oklepajema; `""` postavko za zdaj izpusti. |
| `lit` | Klicljiv objekt, ki prepiše ukazov `checks`: osvetljeno za vrednost namesto za stikalo. |
| `tooltip` | Klicljiv objekt, ki pove, kaj postavka je; za njim se doda tipka, vezana na njen ukaz. |

`option_label(word, (unicode, nerd), glyphs)` izbere simbol, ki ga terminalova stopnja glifov lahko nariše, sicer
besedo. Del `::item` sprejme stanji `:checked` (vklopljeno) in `:disabled` (njegovega ukaza ni mogoče zagnati).

## Glejte tudi

- [`OptionStrip` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), na okvirju katerega navadno stoji
- [Dogodki, ukazi in tipke](../05-events-commands-keys.md) za `checks` in `enables`
