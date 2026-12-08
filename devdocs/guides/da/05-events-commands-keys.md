<!-- source: 720aa5a61f92 -->
# Hændelser, kommandoer og taster

Input bevæger sig ned til den widget, der har fokus; en widgets egne hændelser bevæger sig op fra den. En kommando er
en hændelse, som brugeren beder om med en tast, en menu eller en knap, uanset hvor tastaturet er.

## Hændelser og deres handlers

En [`Event`](../../reference/navkit/events.md#event) er en frosset (frozen) dataclass. Navnet på dens handler udledes
af klassenavnet: fjern `Event`, skriv resten i snake_case, og sæt `on_` foran.

| Hændelse | Handler |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (din egen) | `on_click` |
| `MakeDirectory` (en kommando) | `on_make_directory` |

Hver handler er `async def` og returnerer `True`, når den har håndteret hændelsen.

## At udsende dine egne

Erklær hændelsen, opfør den i widgettens `emits`, og udsend den med [`emit()`](../../reference/navkit/widget.md#widgetemit).
Hændelsen går til widgetten selv, derefter til hver forfader og til sidst til applikationen, og den standser ved den
første handler, der returnerer `True`.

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

Markup kobler et barns hændelse til en metode via dets id: `on_<id>_<event>` (se [Sproget `.nml`](07-nml-syntax.md)).

## Kommandoer

En [`Command`](../../reference/navkit/commands.md#command) er en hændelse med en `title` til menuer og tastelinjen. Den
udsendes fra den widget, der har fokus, og udad, så **den nærmeste widget med handleren udfører den**, uanset hvem der
har bundet tasten.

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

En widgets `keys` afbilder tastespecifikationer på kommandoer. Når en tast når en widget på fokusstien, slås den op i
widgettens tabel før dens `on_key`. Tabellerne flettes ned gennem klassehierarkiet, og en underklasses binding vinder.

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

- **Tastespecifikationer** skrives med små bogstaver og modifikatorerne i rækkefølgen `ctrl+alt+shift+super`; et
  mellemrum er `space`, `+` er `plus`. En akkord er taster adskilt af et mellemrum: `"ctrl+k b"`. En specifikation,
  der ikke kan matche nogen tast, afvises, når klassen oprettes.
- **En kommando, som ingen håndterer, er deaktiveret**, og en deaktiveret kommandos tast falder igennem, som om den
  ikke var bundet.
- **Den nærmeste handler bestemmer.** Overskriv [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal)
  for at sige hvorfor ikke (et gråt menupunkt eller punkt på tastelinjen viser det som værktøjstip);
  [`enables()`](../../reference/navkit/widget.md#widgetenables) er `not refusal(...)`.
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) returnerer `True`/`False` for en til/fra-kommando,
  som en menu viser med et flueben, og `None` for alt andet.
- Aflæs disse fra reaktiv tilstand: menuerne og tastelinjen spørger efter dem i hver frame.

I markup er tabellen en `keys:`-blok på roden:

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## Applikationens tabel

`Application.keys` slås op før enhver widget, for taster der skal virke overalt, og **træder til side, mens en modal
dialog er åben**. Applikationens egen `on_key` ser en tast efter denne tabel og før widgets.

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

## At udføre en kommando fra kode

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) beder om en kommando, som om
dens tast var blevet trykket; menupunkter og knapper på tastelinjen kalder den.
[`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) og
[`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) svarer på det, en menu har brug for at
vise.

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## Tastelinjen

Navigators tastelinje aflæses fra bindingerne: [`app.bindings()`](../../reference/navkit/app/input.md#inputbindings)
er hver tast, der beder om en kommando fra det sted, hvor tastaturet er nu, den nærmeste først.
[`key_label()`](../../reference/navkit/commands.md#key_label) staver en tast til visning, og
[`key_for()`](../../reference/navkit/commands.md#key_for) finder den tast, der udfører en kommando.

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

Tastelinjen viser altså *F3 Vis* fuldt ud og *F4 Redigér* gråt. Taster, som en widget tager uden en tabel (en listes
Space, en tilstands piletaster), tilbydes tastelinjen af [`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints)
som par af `(label, caption)`. Ethvert tastetip hører til på tastelinjen, aldrig i et vindues ramme.
