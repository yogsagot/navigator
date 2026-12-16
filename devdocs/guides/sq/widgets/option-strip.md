<!-- source: 0c7682ce2495 -->
# OptionStrip

Një rresht opsionesh të një dritareje, secili një etiketë e shkurtër në kllapa, e ndezur sa kohë është aktiv dhe që
ndërrohet me një klikim, si ato të redaktuesit dhe të shikuesit në kornizën e tyre të poshtme: `═[↩]═[¶]═`. Çdo
element është një komandë: nëse është i ndezur e tregon përgjigjja e `checks` të komandës, nëse është gri ajo e
`enables`, ndaj shiriti i opsioneve dhe menytë nuk mund të bien kurrë në kundërshtim.

![Një dritare me një shirit opsionesh në kornizën e poshtme, Wrap i ndezur dhe Hidden jo](../../en/widgets/shots/option-strip.svg)

## Në shënjim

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

Elementet janë `OptionItem`, etiketat e të cilave janë objekte të thirrshme (callable), ndaj jepen nga gjysma e
shkruar me dorë, pas konstruktorit: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`.

## Në Python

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

Shiriti vizaton vetëm elementet e tij, asgjë mes tyre, ndaj mbi një kornizë duket vija e vetë kornizës. Merr ngjyrat
e asaj ku qëndron; fleta e stilit e bibliotekës nuk ka rregull që e dallon një element të ndezur nga të tjerët, ndaj
jepini një të tillë aty ku qëndron:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (tasti i dritares) dhe një klikim mbi `[Wrap]` ekzekutojnë të njëjtën komandë, dhe shiriti ndizet nga e
njëjta përgjigje; nuk ka nevojë që t'ia thotë kush.

## Vetitë

| Vetia | Parazgjedhja | Çfarë është |
|---|---|---|
| `items` | `()` | `OptionItem`-et, nga e majta në të djathtë. Zëvendësohen, nuk ndryshohen kurrë në vend. |
| `target` | `None` | E kujt janë opsionet: widget-i nga i cili niset komanda e një klikimi, dhe `checks` e `enables` e të cilit përgjigjen. |
| `room` | `0` | Kolonat që ka në dispozicion; elementet që do ta kalonin lihen jashtë, i fundit i pari. |
| `used_width` | e llogaritur | Sa zënë elementet e shfaqura, që `width` të lidhet me të. |

Një `OptionItem(command, label, lit=None, tooltip=None)`:

| Fusha | Çfarë është |
|---|---|
| `command` | Komanda që ekzekuton një klikim, një klasë ose një instancë. |
| `label` | Një objekt i thirrshëm që jep tekstin mes kllapave; `""` e lë elementin jashtë për momentin. |
| `lit` | Një objekt i thirrshëm që zë vendin e `checks` të komandës: i ndezur për një vlerë dhe jo për një çelës. |
| `tooltip` | Një objekt i thirrshëm që tregon çfarë është elementi; pas tij shtohet tasti i lidhur me komandën e tij. |

`option_label(word, (unicode, nerd), glyphs)` zgjedh një simbol që niveli i glifeve i terminalit mund ta vizatojë,
përndryshe fjalën. Pjesa `::item` merr gjendjet `:checked` (aktiv) dhe `:disabled` (komanda e tij nuk mund të
ekzekutohet).

## Shihni edhe

- [`OptionStrip` në referencën e bibliotekës](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), në kornizën e së cilës zakonisht qëndron
- [Ngjarjet, komandat dhe tastet](../05-events-commands-keys.md) për `checks` dhe `enables`
