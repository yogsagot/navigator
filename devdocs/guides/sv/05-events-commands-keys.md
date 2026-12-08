<!-- source: 720aa5a61f92 -->
# Händelser, kommandon och tangenter

Indata går nedåt till den widget som har fokus; en widgets egna händelser går uppåt från den. Ett kommando är en
händelse som användaren begär, med en tangent, en meny eller en knapp, var tangentbordet än befinner sig.

## Händelser och deras hanterare

En [`Event`](../../reference/navkit/events.md#event) är en fryst dataklass. Namnet på dess hanterare härleds ur
klassnamnet: ta bort `Event`, skriv resten i snake_case och sätt `on_` framför.

| Händelse | Hanterare |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (din egen) | `on_click` |
| `MakeDirectory` (ett kommando) | `on_make_directory` |

Varje hanterare är `async def` och returnerar `True` när den har tagit hand om händelsen.

## Att skicka egna händelser

Deklarera händelsen, lista den i widgetens `emits` och skicka den med
[`emit()`](../../reference/navkit/widget.md#widgetemit). Händelsen går till widgeten själv, sedan till varje förfader
och sist till programmet, och stannar vid den första hanterare som returnerar `True`.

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

Märkspråket kopplar ett barns händelse till en metod via dess id: `on_<id>_<event>` (se
[Språket `.nml`](07-nml-syntax.md)).

## Kommandon

Ett [`Command`](../../reference/navkit/commands.md#command) är en händelse med en `title` för menyer och
tangentraden. Det skickas från den widget som har fokus och utåt, så **den närmaste widget som har hanteraren kör
det**, vem som än har bundit tangenten.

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

## Tangenttabeller

En widgets `keys` avbildar tangentbeskrivningar på kommandon. När en tangent når en widget på fokusvägen slås den upp
i widgetens tabell innan dess `on_key` anropas. Tabellerna slås samman nedåt i klasshierarkin, och underklassens
bindning vinner.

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

- **Tangentbeskrivningar** skrivs med gemener, modifierarna i ordningen `ctrl+alt+shift+super`; ett mellanslag är
  `space`, `+` är `plus`. Ett ackord är tangenter åtskilda av ett blanksteg: `"ctrl+k b"`. En beskrivning som inte
  kan matcha någon tangent avvisas när klassen skapas.
- **Ett kommando som ingen hanterar är inaktiverat**, och ett inaktiverat kommandos tangent faller igenom som om den
  vore obunden.
- **Den närmaste hanteraren bestämmer.** Åsidosätt
  [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal) för att säga varför inte (ett nedtonat
  menyalternativ eller en nedtonad post på tangentraden visar det som verktygstips);
  [`enables()`](../../reference/navkit/widget.md#widgetenables) är `not refusal(...)`.
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) returnerar `True`/`False` för en växlare, vilket
  en meny visar som en bock, och `None` för allt annat.
- Läs dessa ur reaktivt tillstånd: menyerna och tangentraden frågar efter dem i varje bildruta.

I märkspråket är tabellen ett `keys:`-block på roten:

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## Programmets tabell

`Application.keys` slås upp före alla widgetar, för tangenter som måste fungera överallt, och **står åt sidan medan en
modal dialogruta är öppen**. Programmets egen `on_key` ser en tangent efter den tabellen och före widgetarna.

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

## Att köra ett kommando från kod

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) begär ett kommando som om
dess tangent hade tryckts; menyalternativ och knappar på tangentraden anropar den.
[`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) och
[`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) svarar på det en meny behöver visa.

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## Tangentraden

Navigators tangentrad läses av ur bindningarna: [`app.bindings()`](../../reference/navkit/app/input.md#inputbindings)
är varje tangent som begär ett kommando från där tangentbordet är just nu, den närmaste först.
[`key_label()`](../../reference/navkit/commands.md#key_label) stavar en tangent för visning, och
[`key_for()`](../../reference/navkit/commands.md#key_for) hittar tangenten som kör ett kommando.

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

En tangentrad visar alltså *F3 View* fullt ut och *F4 Edit* nedtonat. Tangenter som en widget tar emot utan tabell
(Space i en lista, pilarna i ett läge) erbjuds tangentraden av
[`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) som par av `(label, caption)`. Varje tangenttips hör
hemma på tangentraden, aldrig i ett fönsters ram.
