<!-- source: 0c7682ce2495 -->
# OptionStrip

Rząd opcji okna, każda to krótka etykieta w nawiasach, podświetlona, gdy jest włączona, i przełączana kliknięciem,
tak jak opcje edytora i podglądu na ich dolnej ramce: `═[↩]═[¶]═`. Każda pozycja to polecenie: to, czy jest
podświetlona, jest odpowiedzią `checks` polecenia, a to, czy jest wyszarzona, jego `enables`, więc pasek i menu
nigdy nie mogą sobie przeczyć.

![Okno z paskiem opcji na dolnej ramce, Wrap podświetlone, a Hidden nie](../../en/widgets/shots/option-strip.svg)

## W znacznikach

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

Pozycje to `OptionItem`, których etykiety są obiektami wywoływalnymi, więc podaje się je z ręcznie pisanej połowy, po
konstruktorze: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`.

## W Pythonie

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

Pasek rysuje tylko swoje pozycje, nic pomiędzy nimi, więc na ramce prześwituje jej własna linia. Przyjmuje kolory
tego, w czym siedzi; arkusz biblioteki nie ma reguły, która odróżniałaby podświetloną pozycję od reszty, więc trzeba
ją dodać tam, gdzie pasek siedzi:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (klawisz okna) i kliknięcie `[Wrap]` uruchamiają to samo polecenie, a pasek podświetla się według tej samej
odpowiedzi; nic nie musi mu o tym mówić.

## Właściwości

| Właściwość | Domyślnie | Co to jest |
|---|---|---|
| `items` | `()` | Elementy `OptionItem`, od lewej do prawej. Zastępowane, nigdy zmieniane w miejscu. |
| `target` | `None` | Czyje to opcje: widżet, od którego startuje polecenie kliknięcia i którego `checks` i `enables` odpowiadają. |
| `room` | `0` | Ile jest kolumn; pozycje, które by je przekroczyły, są pomijane, od ostatniej. |
| `used_width` | obliczana | Ile zajmują pokazane pozycje, żeby powiązać z tym `width`. |

`OptionItem(command, label, lit=None, tooltip=None)`:

| Pole | Co to jest |
|---|---|
| `command` | Polecenie uruchamiane kliknięciem, klasa lub instancja. |
| `label` | Obiekt wywoływalny dający tekst między nawiasami; `""` na razie pomija pozycję. |
| `lit` | Obiekt wywoływalny, który zastępuje `checks` polecenia: podświetlenie dla wartości, a nie dla przełącznika. |
| `tooltip` | Obiekt wywoływalny dający opis pozycji; dodaje się po nim klawisz przypisany do jej polecenia. |

`option_label(word, (unicode, nerd), glyphs)` wybiera symbol, który poziom glifów terminala potrafi narysować, a w
przeciwnym razie słowo. Część `::item` przyjmuje stany `:checked` (włączona) i `:disabled` (jej polecenia nie można
uruchomić).

## Zobacz też

- [`OptionStrip` w dokumentacji biblioteki](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), na którego ramce zwykle siedzi
- [Zdarzenia, polecenia i klawisze](../05-events-commands-keys.md) o `checks` i `enables`
