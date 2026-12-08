<!-- source: 720aa5a61f92 -->
# Evenimente, comenzi și taste

Intrarea coboară până la widgetul care are focusul; evenimentele proprii ale unui widget urcă de la el. O comandă este
un eveniment pe care utilizatorul îl cere, prin tastă, meniu sau buton, oriunde s-ar afla tastatura.

## Evenimentele și handlerele lor

Un [`Event`](../../reference/navkit/events.md#event) este un dataclass înghețat (frozen). Numele handlerului său se
deduce din numele clasei: se elimină `Event`, restul se scrie în snake_case și se adaugă prefixul `on_`.

| Eveniment | Handler |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (al dumneavoastră) | `on_click` |
| `MakeDirectory` (o comandă) | `on_make_directory` |

Fiecare handler este `async def` și returnează `True` atunci când a tratat evenimentul.

## Emiterea propriilor evenimente

Declarați evenimentul, treceți-l în `emits` al widgetului și emiteți-l cu
[`emit()`](../../reference/navkit/widget.md#widgetemit). Evenimentul ajunge la widgetul însuși, apoi la fiecare
strămoș, apoi la aplicație, oprindu-se la primul handler care returnează `True`.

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

Marcajul leagă evenimentul unui copil de o metodă prin id-ul acestuia: `on_<id>_<event>` (vedeți
[Limbajul `.nml`](07-nml-syntax.md)).

## Comenzi

O [`Command`](../../reference/navkit/commands.md#command) este un eveniment cu un `title` pentru meniuri și bara de
taste. Este emisă de la widgetul cu focus spre exterior, așa că **o rulează cel mai apropiat widget care are
handlerul**, indiferent cine a legat tasta.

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

## Tabele de taste

`keys` al unui widget asociază specificații de taste cu comenzi. Când o tastă ajunge la un widget de pe calea
focusului, tabelul lui este consultat înaintea lui `on_key`. Tabelele se îmbină de-a lungul ierarhiei de clase, iar
legarea din subclasă câștigă.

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

- **Specificațiile de taste** se scriu cu litere mici, cu modificatorii în ordinea `ctrl+alt+shift+super`; spațiul
  este `space`, iar `+` este `plus`. O combinație în doi pași (chord) înseamnă taste separate printr-un spațiu:
  `"ctrl+k b"`. O specificație care nu poate corespunde niciunei taste este refuzată la crearea clasei.
- **O comandă pe care nu o tratează nimeni este dezactivată**, iar tasta unei comenzi dezactivate trece mai departe
  ca și cum n-ar fi legată.
- **Decide cel mai apropiat handler.** Suprascrieți
  [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal) pentru a spune de ce nu (un element de meniu
  sau de bara de taste afișat cu gri arată motivul ca indiciu);
  [`enables()`](../../reference/navkit/widget.md#widgetenables) este `not refusal(...)`.
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) returnează `True`/`False` pentru un comutator,
  pe care meniul îl arată ca bifă; `None` pentru orice altceva.
- Citiți-le din starea reactivă: meniurile și bara de taste le întreabă la fiecare cadru.

În marcaj, tabelul este un bloc `keys:` pe rădăcină:

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## Tabelul aplicației

`Application.keys` este consultat înaintea oricărui widget, pentru tastele care trebuie să funcționeze oriunde, și
**se dă la o parte cât timp este deschis un modal**. `on_key` propriu al aplicației vede o tastă după acest tabel și
înaintea widgeturilor.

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

## Rularea unei comenzi din cod

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) cere o comandă ca și cum
s-ar fi apăsat tasta ei; elementele de meniu și butoanele barei de taste o apelează.
[`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) și
[`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) răspund la ceea ce un meniu trebuie
să arate.

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## Bara de taste

Bara de taste a lui Navigator este citită din legări: [`app.bindings()`](../../reference/navkit/app/input.md#inputbindings)
reprezintă fiecare tastă care cere o comandă din locul în care se află acum tastatura, cele mai apropiate primele.
[`key_label()`](../../reference/navkit/commands.md#key_label) scrie o tastă pentru afișare, iar
[`key_for()`](../../reference/navkit/commands.md#key_for) găsește tasta care rulează o comandă.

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

Astfel, o bară de taste arată *F3 View* complet și *F4 Edit* cu gri. Tastele pe care un widget le preia fără tabel
(Space într-o listă, săgețile unui mod) sunt oferite barei de taste prin
[`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) ca perechi `(label, caption)`. Orice indiciu de
taste își are locul pe bara de taste, niciodată în chenarul unei ferestre.
