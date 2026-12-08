<!-- source: 720aa5a61f92 -->
# Ereignisse, Befehle und Tasten

Eingaben wandern hinunter zum Widget mit dem Fokus; die eigenen Ereignisse eines Widgets wandern von ihm aus nach oben.
Ein Befehl ist ein Ereignis, das der Benutzer per Taste, Menü oder Schaltfläche anfordert, wo auch immer sich die
Tastatur gerade befindet.

## Ereignisse und ihre Handler

Ein [`Event`](../../reference/navkit/events.md#event) ist eine eingefrorene (frozen) Dataclass. Der Name seines
Handlers wird aus dem Klassennamen abgeleitet: `Event` entfernen, den Rest in snake_case schreiben und `on_` voranstellen.

| Ereignis | Handler |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (Ihr eigenes) | `on_click` |
| `MakeDirectory` (ein Befehl) | `on_make_directory` |

Jeder Handler ist `async def` und gibt `True` zurück, wenn er das Ereignis erledigt hat.

## Eigene Ereignisse senden

Deklarieren Sie das Ereignis, tragen Sie es in `emits` des Widgets ein und senden Sie es mit
[`emit()`](../../reference/navkit/widget.md#widgetemit). Das Ereignis geht an das Widget selbst, dann an jeden seiner
Vorfahren, dann an die Anwendung und endet beim ersten Handler, der `True` zurückgibt.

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

Markup verbindet ein Ereignis eines Kindes über dessen id mit einer Methode: `on_<id>_<event>` (siehe
[Die Sprache `.nml`](07-nml-syntax.md)).

## Befehle

Ein [`Command`](../../reference/navkit/commands.md#command) ist ein Ereignis mit einem `title` für Menüs und die
Tastenleiste. Es wird vom Widget mit dem Fokus aus nach außen gesendet, daher **führt ihn das nächstgelegene Widget mit
dem Handler aus**, egal wer die Taste gebunden hat.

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

## Tastentabellen

Das `keys` eines Widgets ordnet Tastenangaben Befehlen zu. Erreicht eine Taste ein Widget auf dem Fokuspfad, wird
seine Tabelle vor seinem `on_key` befragt. Tabellen werden entlang der Klassenhierarchie zusammengeführt, wobei die
Belegung einer Unterklasse gewinnt.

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

- **Tastenangaben** sind kleingeschrieben, Modifikatoren in der Reihenfolge `ctrl+alt+shift+super`; ein Leerzeichen
  ist `space`, `+` ist `plus`. Eine Tastenfolge (Chord) besteht aus Tasten, getrennt durch ein Leerzeichen:
  `"ctrl+k b"`. Eine Angabe, die zu keiner Taste passen kann, wird schon beim Erzeugen der Klasse abgewiesen.
- **Ein Befehl, den niemand behandelt, ist deaktiviert**, und die Taste eines deaktivierten Befehls fällt durch, als
  wäre sie nicht belegt.
- **Der nächstgelegene Handler entscheidet.** Überschreiben Sie
  [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal), um den Grund für ein Nein zu nennen (ein
  ausgegrauter Menüpunkt oder Eintrag der Tastenleiste zeigt ihn als Tooltip);
  [`enables()`](../../reference/navkit/widget.md#widgetenables) ist `not refusal(...)`.
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) gibt für einen Umschalter `True`/`False` zurück,
  was ein Menü als Häkchen zeigt; für alles andere `None`.
- Lesen Sie diese Werte aus reaktivem Zustand: Menüs und die Tastenleiste fragen sie in jedem Frame ab.

Im Markup ist die Tabelle ein `keys:`-Block an der Wurzel:

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## Die Tabelle der Anwendung

`Application.keys` wird vor jedem Widget befragt, für Tasten, die überall funktionieren müssen, und **tritt zurück,
solange ein modales Fenster offen ist**. Das eigene `on_key` der Anwendung sieht eine Taste nach dieser Tabelle und vor
den Widgets.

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

## Einen Befehl aus Code ausführen

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) fordert einen Befehl an,
als wäre seine Taste gedrückt worden; Menüpunkte und Schaltflächen der Tastenleiste rufen es auf.
[`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) und
[`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) beantworten, was ein Menü anzeigen muss.

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## Die Tastenleiste

Navigators Tastenleiste wird aus den Belegungen abgelesen:
[`app.bindings()`](../../reference/navkit/app/input.md#inputbindings) sind alle Tasten, die von der aktuellen Position
der Tastatur aus einen Befehl anfordern, die nächstgelegenen zuerst.
[`key_label()`](../../reference/navkit/commands.md#key_label) schreibt eine Taste zur Anzeige aus, und
[`key_for()`](../../reference/navkit/commands.md#key_for) findet die Taste, die einen Befehl ausführt.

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

Eine Tastenleiste zeigt also *F3 View* vollständig und *F4 Edit* ausgegraut. Tasten, die ein Widget ohne Tabelle
annimmt (die Leertaste einer Liste, die Pfeiltasten eines Modus), bietet
[`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) der Tastenleiste als Paare `(label, caption)` an.
Jeder Tastenhinweis gehört in die Tastenleiste, nie in den Rahmen eines Fensters.
