<!-- source: 720aa5a61f92 -->
# Notikumi, komandas un taustiņi

Ievade virzās lejup līdz logrīkam, kuram ir fokuss; paša logrīka notikumi virzās no tā augšup. Komanda ir notikums,
ko lietotājs pieprasa ar taustiņu, izvēlni vai pogu, lai kur arī atrastos tastatūra.

## Notikumi un to apstrādātāji

[`Event`](../../reference/navkit/events.md#event) ir nemainīga (frozen) datu klase. Tās apstrādātāja nosaukums tiek
atvasināts no klases nosaukuma: nometiet `Event`, pārējo pierakstiet snake_case un priekšā pielieciet `on_`.

| Notikums | Apstrādātājs |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (jūsu) | `on_click` |
| `MakeDirectory` (komanda) | `on_make_directory` |

Katrs apstrādātājs ir `async def` un atgriež `True`, kad ir notikumu apstrādājis.

## Savu notikumu izsūtīšana

Deklarējiet notikumu, ierakstiet to logrīka `emits` sarakstā un izsūtiet to ar
[`emit()`](../../reference/navkit/widget.md#widgetemit). Notikums nonāk pie paša logrīka, tad pie katra tā senča, tad
pie lietotnes, un apstājas pie pirmā apstrādātāja, kas atgriež `True`.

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

Iezīmēšana piesaista bērna notikumu metodei pēc bērna id: `on_<id>_<event>` (skatiet
[Valodu `.nml`](07-nml-syntax.md)).

## Komandas

[`Command`](../../reference/navkit/commands.md#command) ir notikums ar `title` izvēlnēm un taustiņu joslai. To izsūta
no logrīka, kuram ir fokuss, uz āru, tāpēc **komandu izpilda tuvākais logrīks, kuram ir apstrādātājs**, lai kas arī
būtu piesaistījis taustiņu.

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

## Taustiņu tabulas

Logrīka `keys` sasaista taustiņu aprakstus ar komandām. Kad taustiņš sasniedz logrīku, kas ir fokusa ceļā, vispirms
tiek meklēts tā tabulā un tikai tad izsaukts tā `on_key`. Tabulas tiek apvienotas pa klašu hierarhiju lejup, un
uzvar apakšklases piesaiste.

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

- **Taustiņu apraksti** ir ar mazajiem burtiem, modifikatori secībā `ctrl+alt+shift+super`; atstarpe ir `space`,
  `+` ir `plus`. Akords ir taustiņi, atdalīti ar atstarpi: `"ctrl+k b"`. Aprakstu, kas nevar atbilst nevienam
  taustiņam, noraida jau klases izveides brīdī.
- **Komanda, ko neviens neapstrādā, ir atspējota**, un atspējotas komandas taustiņš tiek nodots tālāk tā, it kā tas
  nebūtu piesaistīts.
- **Izšķir tuvākais apstrādātājs.** Pārdefinējiet
  [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal), lai pateiktu, kāpēc ne (pelēkots izvēlnes
  vienums vai taustiņu joslas vienums to parāda kā rīka padomu);
  [`enables()`](../../reference/navkit/widget.md#widgetenables) ir `not refusal(...)`.
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) pārslēdzējam atgriež `True`/`False`, ko izvēlne
  parāda kā atzīmi; visam pārējam `None`.
- Nolasiet tos no reaktīva stāvokļa: izvēlnes un taustiņu josla tiem jautā katrā kadrā.

Iezīmēšanā tabula ir `keys:` bloks saknē:

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## Lietotnes tabula

`Application.keys` tiek skatīta pirms jebkura logrīka, taustiņiem, kuriem jādarbojas visur, un **atkāpjas, kamēr ir
atvērts modāls logs**. Lietotnes pašas `on_key` taustiņu redz pēc šīs tabulas un pirms logrīkiem.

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

## Komandas izpilde no koda

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) pieprasa komandu tā, it
kā būtu nospiests tās taustiņš; to izsauc izvēlnes vienumi un taustiņu joslas pogas.
[`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) un
[`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) atbild uz to, kas izvēlnei jārāda.

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## Taustiņu josla

Navigator taustiņu josla tiek nolasīta no piesaistēm: [`app.bindings()`](../../reference/navkit/app/input.md#inputbindings)
ir katrs taustiņš, kas pieprasa komandu no tās vietas, kur tagad ir tastatūra, tuvākie vispirms.
[`key_label()`](../../reference/navkit/commands.md#key_label) uzraksta taustiņu attēlošanai, un
[`key_for()`](../../reference/navkit/commands.md#key_for) atrod taustiņu, kas izpilda komandu.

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

Tātad taustiņu josla rāda *F3 View* pilnā krāsā un *F4 Edit* pelēkotu. Taustiņus, ko logrīks uztver bez tabulas
(saraksta Space, režīma bultiņas), taustiņu joslai piedāvā
[`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) kā pārus `(label, caption)`. Katrai taustiņa
norādei vieta ir taustiņu joslā, nekad loga rāmī.
