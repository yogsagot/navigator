<!-- source: 720aa5a61f92 -->
# Događaji, naredbe i tipke

Unos putuje prema dolje do widgeta koji ima fokus; vlastiti događaji widgeta putuju od njega prema gore. Naredba je
događaj koji korisnik zatraži tipkom, izbornikom ili gumbom, ma gdje bila tipkovnica.

## Događaji i njihovi rukovatelji

[`Event`](../../reference/navkit/events.md#event) je zamrznuti (frozen) dataclass. Ime njegova rukovatelja (handler)
izvodi se iz imena klase: uklonite `Event`, ostatak pretvorite u snake_case i dodajte prefiks `on_`.

| Događaj | Rukovatelj |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (vaš) | `on_click` |
| `MakeDirectory` (naredba) | `on_make_directory` |

Svaki je rukovatelj `async def` i vraća `True` kada je obradio događaj.

## Odašiljanje vlastitih događaja

Deklarirajte događaj, navedite ga u `emits` widgeta i odašiljite ga s
[`emit()`](../../reference/navkit/widget.md#widgetemit). Događaj ide samom widgetu, zatim svakom pretku, zatim
aplikaciji, i zaustavlja se na prvom rukovatelju koji vrati `True`.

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

Označavanje (markup) povezuje događaj djeteta s metodom preko njegova id-a: `on_<id>_<event>` (vidi
[Jezik `.nml`](07-nml-syntax.md)).

## Naredbe

[`Command`](../../reference/navkit/commands.md#command) je događaj s `title` za izbornike i traku tipki. Odašilje se
od widgeta s fokusom prema van, pa **naredbu izvršava najbliži widget koji ima rukovatelj**, bez obzira na to tko je
vezao tipku.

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

## Tablice tipki

`keys` widgeta preslikava specifikacije tipki u naredbe. Kada tipka stigne do widgeta na putu fokusa, njegova se
tablica pretražuje prije njegova `on_key`. Tablice se spajaju niz hijerarhiju klasa, a vezanje podklase ima prednost.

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

- **Specifikacije tipki** pišu se malim slovima, s modifikatorima redom `ctrl+alt+shift+super`; razmak je `space`,
  a `+` je `plus`. Akord su tipke odvojene razmakom: `"ctrl+k b"`. Specifikacija koja ne može odgovarati nijednoj
  tipki odbija se već pri stvaranju klase.
- **Naredba koju nitko ne obrađuje onemogućena je**, a tipka onemogućene naredbe propada dalje kao da nije vezana.
- **Odlučuje najbliži rukovatelj.** Nadjačajte [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal)
  da kažete zašto ne (zasivljena stavka izbornika ili trake tipki to prikazuje kao opis alata);
  [`enables()`](../../reference/navkit/widget.md#widgetenables) je `not refusal(...)`.
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) vraća `True`/`False` za preklopnik, što izbornik
  prikazuje kvačicom; `None` za sve ostalo.
- Čitajte ih iz reaktivnog stanja: izbornici i traka tipki pitaju ih u svakom okviru (frame).

U označavanju je tablica blok `keys:` na korijenu:

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## Tablica aplikacije

`Application.keys` pretražuje se prije svakog widgeta, za tipke koje moraju raditi posvuda, i **povlači se dok je
otvoren modalni prozor**. Vlastiti `on_key` aplikacije vidi tipku nakon te tablice, a prije widgeta.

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

## Pokretanje naredbe iz koda

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) traži naredbu kao da je
pritisnuta njezina tipka; pozivaju je stavke izbornika i gumbi trake tipki.
[`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) i
[`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) odgovaraju na ono što izbornik treba
prikazati.

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## Traka tipki

Navigatorova traka tipki čita se iz vezanja: [`app.bindings()`](../../reference/navkit/app/input.md#inputbindings)
su sve tipke koje traže neku naredbu s mjesta na kojem je tipkovnica sada, najbliže prve.
[`key_label()`](../../reference/navkit/commands.md#key_label) ispisuje tipku za prikaz, a
[`key_for()`](../../reference/navkit/commands.md#key_for) pronalazi tipku koja izvršava naredbu.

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

Traka tipki stoga prikazuje *F3 View* u punoj boji, a *F4 Edit* zasivljeno. Tipke koje widget prima bez tablice
(razmaknica u popisu, strelice u nekom načinu rada) nudi traci tipki
[`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) kao parove `(label, caption)`. Svakoj naznaci
tipke mjesto je na traci tipki, nikad u okviru prozora.
