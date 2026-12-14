<!-- source: 0c7682ce2495 -->
# OptionStrip

Un rând cu opțiunile unei ferestre, fiecare o etichetă scurtă între paranteze drepte, aprinsă cât timp este activă și
comutată printr-un clic, cum sunt cele ale editorului și ale vizualizatorului pe cadrul lor de jos: `═[↩]═[¶]═`.
Fiecare element este o comandă: dacă este aprins este răspunsul lui `checks` pentru acea comandă, dacă este estompat,
al lui `enables`, astfel încât banda și meniurile nu pot fi niciodată în dezacord.

![O fereastră cu o bandă de opțiuni pe cadrul de jos, cu Wrap aprins și Hidden stins](../../en/widgets/shots/option-strip.svg)

## În marcaj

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

Elementele sunt `OptionItem`, ale căror etichete sunt obiecte apelabile (callable), deci se dau din jumătatea scrisă
manual, după constructor: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`.

## În Python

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

Banda desenează doar elementele sale, nimic între ele, deci pe un cadru se vede linia cadrului însuși. Ia culorile
locului în care stă; foaia de stil a bibliotecii nu are nicio regulă care să deosebească un element aprins de
celelalte, deci dați-i una acolo unde stă:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (tasta ferestrei) și un clic pe `[Wrap]` rulează aceeași comandă, iar banda se aprinde după același răspuns;
nu trebuie să-i spună nimeni nimic.

## Proprietăți

| Proprietate | Implicit | Ce este |
|---|---|---|
| `items` | `()` | Elementele `OptionItem`, de la stânga la dreapta. Se înlocuiesc, nu se modifică pe loc. |
| `target` | `None` | Ale cui sunt opțiunile: widgetul de la care pornește comanda unui clic și ale cărui `checks` și `enables` răspund. |
| `room` | `0` | Câte coloane sunt disponibile; elementele care le-ar depăși sunt omise, începând cu ultimul. |
| `used_width` | calculată | Cât ocupă elementele afișate, pentru a lega `width` de ea. |

Un `OptionItem(command, label, lit=None, tooltip=None)`:

| Câmp | Ce este |
|---|---|
| `command` | Comanda pe care o rulează un clic, o clasă sau o instanță. |
| `label` | Un obiect apelabil care dă textul dintre paranteze; `""` omite deocamdată elementul. |
| `lit` | Un obiect apelabil care înlocuiește `checks` al comenzii: aprins pentru o valoare, nu pentru un comutator. |
| `tooltip` | Un obiect apelabil care spune ce este elementul; tasta legată de comanda sa se adaugă după el. |

`option_label(word, (unicode, nerd), glyphs)` alege un simbol pe care nivelul de glife al terminalului îl poate
desena, altfel cuvântul. Partea `::item` primește stările `:checked` (activ) și `:disabled` (comanda sa nu poate
rula).

## Vedeți și

- [`OptionStrip` în referința bibliotecii](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), pe al cărei cadru stă de obicei
- [Evenimente, comenzi și taste](../05-events-commands-keys.md) pentru `checks` și `enables`
