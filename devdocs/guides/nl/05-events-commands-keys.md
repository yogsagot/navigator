<!-- source: 720aa5a61f92 -->
# Events, opdrachten en toetsen

Invoer reist omlaag naar de widget met de focus; de eigen events van een widget reizen vanaf die widget omhoog. Een
opdracht is een event waar de gebruiker om vraagt, met een toets, een menu of een knop, waar het toetsenbord zich ook
bevindt.

## Events en hun handlers

Een [`Event`](../../reference/navkit/events.md#event) is een bevroren (frozen) dataclass. De naam van zijn handler
wordt afgeleid van de klassenaam: haal `Event` weg, schrijf de rest in snake_case en zet er `on_` voor.

| Event | Handler |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (van uzelf) | `on_click` |
| `MakeDirectory` (een opdracht) | `on_make_directory` |

Elke handler is `async def` en geeft `True` terug wanneer hij het event heeft afgehandeld.

## Uw eigen events uitzenden

Declareer het event, zet het in de `emits` van de widget en zend het uit met
[`emit()`](../../reference/navkit/widget.md#widgetemit). Het event gaat eerst naar de widget zelf, dan naar elke
voorouder en dan naar de applicatie, en stopt bij de eerste handler die `True` teruggeeft.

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

Opmaak koppelt het event van een kindwidget via zijn id aan een methode: `on_<id>_<event>` (zie
[De taal `.nml`](07-nml-syntax.md)).

## Opdrachten

Een [`Command`](../../reference/navkit/commands.md#command) is een event met een `title` voor menu's en de
toetsenbalk. Het wordt vanaf de widget met de focus naar buiten uitgezonden, dus **de dichtstbijzijnde widget met de
handler voert het uit**, wie de toets ook heeft gebonden.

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

## Toetsentabellen

De `keys` van een widget koppelen toetsspecificaties aan opdrachten. Wanneer een toets een widget op het focuspad
bereikt, wordt eerst de tabel van die widget geraadpleegd en pas daarna zijn `on_key`. Tabellen worden langs de
klassenhiërarchie omlaag samengevoegd, waarbij de binding van een subklasse wint.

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

- **Toetsspecificaties** zijn in kleine letters, met de modifiers in de volgorde `ctrl+alt+shift+super`; een spatie is
  `space`, `+` is `plus`. Een akkoord bestaat uit toetsen gescheiden door een spatie: `"ctrl+k b"`. Een specificatie
  die met geen enkele toets kan overeenkomen, wordt geweigerd wanneer de klasse wordt aangemaakt.
- **Een opdracht die niemand afhandelt, is uitgeschakeld**, en de toets van een uitgeschakelde opdracht valt door
  alsof hij niet gebonden is.
- **De dichtstbijzijnde handler beslist.** Overschrijf
  [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal) om te zeggen waarom niet (een grijs menu-item
  of item op de toetsenbalk toont dat als tooltip);
  [`enables()`](../../reference/navkit/widget.md#widgetenables) is `not refusal(...)`.
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) geeft `True`/`False` terug voor een schakelaar,
  wat een menu als vinkje toont; `None` voor al het andere.
- Lees deze uit reactieve toestand: menu's en de toetsenbalk vragen ze bij elk frame op.

In opmaak is de tabel een `keys:`-blok op de root:

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## De tabel van de applicatie

`Application.keys` wordt vóór elke widget geraadpleegd, voor toetsen die overal moeten werken, en **gaat opzij
zolang er een modaal venster open is**. De eigen `on_key` van de applicatie ziet een toets na die tabel en vóór de
widgets.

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

## Een opdracht vanuit code uitvoeren

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) vraagt om een opdracht
alsof de toets ervan was ingedrukt; menu-items en knoppen op de toetsenbalk roepen deze aan.
[`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) en
[`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) beantwoorden wat een menu moet tonen.

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## De toetsenbalk

De toetsenbalk van Navigator wordt uit de bindingen afgelezen:
[`app.bindings()`](../../reference/navkit/app/input.md#inputbindings) is elke toets die om een opdracht vraagt vanaf
de plek waar het toetsenbord nu is, de dichtstbijzijnde eerst.
[`key_label()`](../../reference/navkit/commands.md#key_label) spelt een toets uit om te tonen, en
[`key_for()`](../../reference/navkit/commands.md#key_for) vindt de toets die een opdracht uitvoert.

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

Een toetsenbalk toont dus *F3 View* volledig en *F4 Edit* grijs. Toetsen die een widget zonder tabel afhandelt (de
spatie van een lijst, de pijltjestoetsen van een modus) worden aan de toetsenbalk aangeboden door
[`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) als paren `(label, caption)`. Elke toetshint hoort op
de toetsenbalk, nooit in het kader van een venster.
