<!-- source: 720aa5a61f92 -->
# Hendelser, kommandoer og taster

Inndata går nedover til widgeten som har fokus; en widgets egne hendelser går oppover fra den. En kommando er en
hendelse brukeren ber om, med en tast, en meny eller en knapp, uansett hvor tastaturet er.

## Hendelser og behandlerne deres

En [`Event`](../../reference/navkit/events.md#event) er en frossen dataclass. Navnet på behandleren utledes av
klassenavnet: fjern `Event`, skriv resten i snake_case og sett `on_` foran.

| Hendelse | Behandler |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (din egen) | `on_click` |
| `MakeDirectory` (en kommando) | `on_make_directory` |

Hver behandler er `async def` og returnerer `True` når den har tatt hånd om hendelsen.

## Sende dine egne

Deklarer hendelsen, før den opp i widgetens `emits`, og send den med
[`emit()`](../../reference/navkit/widget.md#widgetemit). Hendelsen går til widgeten selv, deretter til hver forfar og
til slutt til programmet, og stopper ved den første behandleren som returnerer `True`.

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

Markering kobler et barns hendelse til en metode etter id-en: `on_<id>_<event>` (se
[Språket `.nml`](07-nml-syntax.md)).

## Kommandoer

En [`Command`](../../reference/navkit/commands.md#command) er en hendelse med en `title` for menyer og tastelinjen. Den
sendes fra widgeten med fokus og utover, så **den nærmeste widgeten med behandleren kjører den**, uansett hvem som
bandt tasten.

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

## Tastetabeller

En widgets `keys` kobler tastespesifikasjoner til kommandoer. Når en tast når en widget på fokusstien, slås den opp i
widgetens tabell før `on_key`. Tabellene flettes nedover klassehierarkiet, og en underklasses binding vinner.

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

- **Tastespesifikasjoner** skrives med små bokstaver, med modifikatorene i rekkefølgen `ctrl+alt+shift+super`; et
  mellomrom er `space`, `+` er `plus`. En akkord er taster skilt med et blankt tegn: `"ctrl+k b"`. En spesifikasjon
  som ikke kan passe til noen tast, avvises når klassen opprettes.
- **En kommando ingen behandler, er deaktivert**, og tasten til en deaktivert kommando faller gjennom som om den var
  ubundet.
- **Den nærmeste behandleren avgjør.** Overstyr
  [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal) for å si hvorfor ikke (et nedtonet menypunkt
  eller element på tastelinjen viser det som verktøytips);
  [`enables()`](../../reference/navkit/widget.md#widgetenables) er `not refusal(...)`.
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) returnerer `True`/`False` for en av/på-bryter,
  som en meny viser som en hake; `None` for alt annet.
- Les disse fra reaktiv tilstand: menyer og tastelinjen spør om dem i hvert bilde.

I markering er tabellen en `keys:`-blokk på roten:

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## Programmets tabell

`Application.keys` slås opp før noen widget, for taster som må virke overalt, og **trer til side mens en modal er
oppe**. Programmets egen `on_key` ser en tast etter den tabellen og før widgetene.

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

## Kjøre en kommando fra kode

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) ber om en kommando som om
tasten dens var trykket; menypunkter og knapper på tastelinjen kaller den.
[`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) og
[`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) svarer på det en meny trenger å vise.

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## Tastelinjen

Navigators tastelinje leses av bindingene: [`app.bindings()`](../../reference/navkit/app/input.md#inputbindings) er
hver tast som ber om en kommando fra der tastaturet er nå, den nærmeste først.
[`key_label()`](../../reference/navkit/commands.md#key_label) staver en tast for visning, og
[`key_for()`](../../reference/navkit/commands.md#key_for) finner tasten som kjører en kommando.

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

Dermed viser en tastelinje *F3 View* fullt ut og *F4 Edit* nedtonet. Taster en widget tar imot uten tabell (en listes
Space, en modus' piltaster) tilbys tastelinjen av
[`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) som `(label, caption)`-par. Hvert tastehint hører
hjemme på tastelinjen, aldri i et vindus ramme.
