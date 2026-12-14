<!-- source: 0c7682ce2495 -->
# OptionStrip

Redak mogućnosti prozora, svaka kratka oznaka u zagradama, osvijetljena dok je uključena i prebacivana klikom, kao što su one uređivača i preglednika na njihovu donjem rubu okvira: `═[↩]═[¶]═`. Svaka je stavka naredba: je li osvijetljena odgovor je metode `checks` te naredbe, je li zasivljena odgovor metode `enables`, pa se traka i izbornici nikad ne mogu razilaziti.

![Prozor s trakom mogućnosti na donjem rubu okvira, Wrap osvijetljen, a Hidden ne](../../en/widgets/shots/option-strip.svg)

## U označavanju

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

Stavke su `OptionItem`, čije su oznake pozivljivi objekti (callable), pa se zadaju iz ručno pisane polovice, nakon konstruktora: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`.

## U Pythonu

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

Traka iscrtava samo svoje stavke, ništa između njih, pa se na okviru vidi vlastita crta okvira. Preuzima boje onoga u čemu stoji; stilska tablica knjižnice nema pravilo koje osvijetljenu stavku razlikuje od ostalih, pa joj ga dajte ondje gdje stoji:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (tipka prozora) i klik na `[Wrap]` pokreću istu naredbu, a traka se osvjetljava prema istom odgovoru; ništa joj to ne mora javiti.

## Svojstva

| Svojstvo | Zadano | Što je |
|---|---|---|
| `items` | `()` | Stavke `OptionItem`, slijeva nadesno. Zamjenjuju se, nikad se ne mijenjaju na mjestu. |
| `target` | `None` | Čije su to mogućnosti: widget od kojeg kreće naredba klika i čiji `checks` i `enables` odgovaraju. |
| `room` | `0` | Raspoloživi stupci; stavke koje bi ih premašile izostavljaju se, posljednja prva. |
| `used_width` | izračunato | Koliko prikazane stavke zauzimaju, kako bi se `width` vezao na to. |

`OptionItem(command, label, lit=None, tooltip=None)`:

| Polje | Što je |
|---|---|
| `command` | Naredba koju klik pokreće, klasa ili instanca. |
| `label` | Pozivljivi objekt koji daje tekst između zagrada; `""` zasad izostavlja stavku. |
| `lit` | Pozivljivi objekt koji nadjačava `checks` naredbe: osvijetljeno za vrijednost, a ne za prekidač. |
| `tooltip` | Pozivljivi objekt koji kaže što je stavka; tipka vezana uz njezinu naredbu dodaje se iza toga. |

`option_label(word, (unicode, nerd), glyphs)` bira simbol koji razina glifova terminala može nacrtati, inače riječ. Dio `::item` prima stanja `:checked` (uključeno) i `:disabled` (njegova se naredba ne može pokrenuti).

## Vidi također

- [`OptionStrip` u referentnom priručniku knjižnice](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), na čijem okviru obično stoji
- [Događaji, naredbe i tipke](../05-events-commands-keys.md) za `checks` i `enables`
