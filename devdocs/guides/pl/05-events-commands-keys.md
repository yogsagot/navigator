<!-- source: 720aa5a61f92 -->
# Zdarzenia, polecenia i klawisze

Wejście wędruje w dół do widżetu z fokusem; własne zdarzenia widżetu wędrują od niego w górę. Polecenie to zdarzenie,
o które prosi użytkownik — klawiszem, z menu lub przyciskiem — niezależnie od tego, gdzie jest klawiatura.

## Zdarzenia i ich procedury obsługi

[`Event`](../../reference/navkit/events.md#event) to zamrożona klasa danych (frozen dataclass). Nazwa jej procedury
obsługi wynika z nazwy klasy: usuwa się `Event`, resztę zapisuje w snake_case i dodaje przedrostek `on_`.

| Zdarzenie | Procedura obsługi |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (własne) | `on_click` |
| `MakeDirectory` (polecenie) | `on_make_directory` |

Każda procedura obsługi jest `async def` i zwraca `True`, gdy obsłużyła zdarzenie.

## Wysyłanie własnych zdarzeń

Należy zadeklarować zdarzenie, wpisać je do `emits` widżetu i wysłać przez
[`emit()`](../../reference/navkit/widget.md#widgetemit). Zdarzenie trafia do samego widżetu, potem do każdego przodka,
a na końcu do aplikacji i zatrzymuje się na pierwszej procedurze obsługi, która zwróci `True`.

```python
from dataclasses import dataclass

from navkit.events import Event


@dataclass(frozen=True, slots=True)
class PickedEvent(Event):  # handled by on_picked
    name: str
```

<!-- test -->
```python
from navkit.application import Application
from navkit.events import Event, KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class PickedEvent(Event):  # no fields, so no @dataclass needed
    pass


class Chooser(Widget):
    emits = (PickedEvent,)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True

    async def on_key(self, event):
        if event.matches("enter"):
            await self.emit(PickedEvent())
            return True
        return False


class Window(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.picked = 0
        self.chooser = self.add(Chooser())

    async def on_picked(self, event):
        self.picked += 1
        return True


window = Window()
app = Application(window, terminal=FakeTerminal())
window.chooser.focus()
run_app(app, [KeyEvent("enter")])
assert window.picked == 1
```

Znaczniki łączą zdarzenie dziecka z metodą przez jego id: `on_<id>_<event>` (zob. [Język `.nml`](07-nml-syntax.md)).

## Polecenia

[`Command`](../../reference/navkit/commands.md#command) to zdarzenie z tytułem (`title`) dla menu i paska klawiszy.
Jest wysyłane od widżetu z fokusem na zewnątrz, więc **wykonuje je najbliższy widżet, który ma procedurę obsługi**,
niezależnie od tego, kto powiązał klawisz.

```python
from dataclasses import dataclass

from navkit.commands import Command


class MakeDirectory(Command):
    title = "Make directory"
    key_title = "MkDir"  # shorter, for the key bar


@dataclass(frozen=True, slots=True)
class GoTo(Command):  # a command with fields is a dataclass
    title = "Go to"
    line: int = 0
```

## Tablice klawiszy

`keys` widżetu odwzorowuje specyfikacje klawiszy na polecenia. Gdy klawisz dociera do widżetu na ścieżce fokusu, jego
tablica jest sprawdzana przed jego `on_key`. Tablice łączą się w dół hierarchii klas; wygrywa powiązanie podklasy.

<!-- test -->
```python
from navkit.application import Application
from navkit.commands import Command
from navkit.events import KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Save(Command):
    title = "Save"


class Editor(Widget):
    keys = {"ctrl+s": Save, "f2": Save}

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True
        self.saved = 0
        self.modified = False

    def refusal(self, command):
        if isinstance(command, Save) and not self.modified:
            return "Nothing to save"
        return ""

    async def on_save(self, command):
        self.saved += 1
        self.modified = False
        return True

    async def on_key(self, event):
        if event.is_printable:
            self.modified = True
            return True
        return False


editor = Editor()
app = Application(editor, terminal=FakeTerminal())
editor.focus()
run_app(app, [KeyEvent("f2"), KeyEvent("a", "a"), KeyEvent("s", ctrl=True)])
assert editor.saved == 1  # the first F2 found Save disabled, so the key fell through
assert not app.command_enabled(Save)
```

- **Specyfikacje klawiszy** pisze się małymi literami, z modyfikatorami w kolejności `ctrl+alt+shift+super`; spacja
  to `space`, `+` to `plus`. Akord to klawisze rozdzielone odstępem: `"ctrl+k b"`. Specyfikacja, która nie może
  pasować do żadnego klawisza, jest odrzucana już przy tworzeniu klasy.
- **Polecenie, którego nikt nie obsługuje, jest wyłączone**, a klawisz wyłączonego polecenia przechodzi dalej, jakby
  nie był powiązany.
- **Decyduje najbliższa procedura obsługi.** Przesłonięcie
  [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal) pozwala powiedzieć, dlaczego nie (wyszarzona
  pozycja menu lub paska klawiszy pokazuje to jako podpowiedź);
  [`enables()`](../../reference/navkit/widget.md#widgetenables) to `not refusal(...)`.
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) zwraca `True`/`False` dla przełącznika, co menu
  pokazuje jako znacznik wyboru; `None` dla wszystkiego innego.
- Odpowiedzi należy brać ze stanu reaktywnego: menu i pasek klawiszy pytają o nie w każdej klatce.

W znacznikach tablica jest blokiem `keys:` w korzeniu:

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## Tablica aplikacji

`Application.keys` jest sprawdzana przed wszystkimi widżetami — dla klawiszy, które muszą działać wszędzie — i
**ustępuje, gdy otwarte jest okno modalne**. Własne `on_key` aplikacji widzi klawisz po tej tablicy, a przed
widżetami.

```python
from navkit.application import Application
from navkit.commands import Command


class Quit(Command):
    title = "Quit"


class MyApp(Application):
    keys = {"alt+x": Quit, "f10": OpenMenu}

    async def on_quit(self, command):
        self.exit()
        return True
```

## Uruchamianie polecenia z kodu

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) prosi o polecenie tak,
jakby naciśnięto jego klawisz; wywołują ją pozycje menu i przyciski paska klawiszy.
[`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) i
[`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) odpowiadają na to, co menu musi
pokazać.

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## Pasek klawiszy

Pasek klawiszy Navigatora jest odczytywany z powiązań: [`app.bindings()`](../../reference/navkit/app/input.md#inputbindings)
to wszystkie klawisze, które prowadzą do polecenia z miejsca, w którym jest teraz klawiatura, od najbliższego.
[`key_label()`](../../reference/navkit/commands.md#key_label) zapisuje klawisz do pokazania, a
[`key_for()`](../../reference/navkit/commands.md#key_for) znajduje klawisz, który uruchamia polecenie.

<!-- test -->
```python
from navkit.application import Application
from navkit.commands import Command, key_for, key_label
from navkit.widget import Widget


class View(Command):
    title = "View"


class Edit(Command):
    title = "Edit"


class Files(Widget):
    keys = {"f3": View, "f4": Edit}

    async def on_view(self, command):
        return True


files = Files()
app = Application(files)
files.can_focus = True
files.focus()
assert {key: type(command) for key, command in app.bindings().items()} == {"f3": View, "f4": Edit}
assert app.command_enabled(View) and not app.command_enabled(Edit)  # nobody handles Edit
assert key_label(key_for(app, View)) == "F3"
```

Pasek klawiszy pokazuje więc *F3 View* w pełni, a *F4 Edit* wyszarzone. Klawisze, które widżet przyjmuje bez tablicy
(Space listy, strzałki jakiegoś trybu), są proponowane paskowi klawiszy przez
[`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) jako pary `(label, caption)`. Każda podpowiedź
klawisza należy do paska klawiszy, nigdy do ramki okna.
