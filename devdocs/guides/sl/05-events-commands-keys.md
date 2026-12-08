<!-- source: 720aa5a61f92 -->
# Dogodki, ukazi in tipke

Vnos potuje navzdol do gradnika s fokusom; lastni dogodki gradnika potujejo od njega navzgor. Ukaz je dogodek, ki ga
uporabnik zahteva s tipko, menijem ali gumbom, kjer koli je tipkovnica.

## Dogodki in njihovi obravnavalniki

[`Event`](../../reference/navkit/events.md#event) je zamrznjen (frozen) dataclass. Ime njegovega obravnavalnika se
izpelje iz imena razreda: odstranite `Event`, preostanek zapišite v snake_case in mu dodajte predpono `on_`.

| Dogodek | Obravnavalnik |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (vaš) | `on_click` |
| `MakeDirectory` (ukaz) | `on_make_directory` |

Vsak obravnavalnik je `async def` in vrne `True`, ko je dogodek obravnaval.

## Oddajanje lastnih dogodkov

Deklarirajte dogodek, ga navedite v `emits` gradnika in ga oddajte z
[`emit()`](../../reference/navkit/widget.md#widgetemit). Dogodek gre najprej gradniku samemu, nato vsakemu predniku in
nato aplikaciji ter se ustavi pri prvem obravnavalniku, ki vrne `True`.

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

Oznake povežejo dogodek otroka z metodo prek njegovega id-ja: `on_<id>_<event>` (glejte
[Jezik `.nml`](07-nml-syntax.md)).

## Ukazi

[`Command`](../../reference/navkit/commands.md#command) je dogodek z naslovom `title` za menije in vrstico tipk.
Oddan je od gradnika s fokusom navzven, zato ga **izvede najbližji gradnik z obravnavalnikom**, ne glede na to, kdo je
tipko vezal.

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

## Tabele tipk

`keys` gradnika preslika opise tipk v ukaze. Ko tipka doseže gradnik na poti fokusa, se njegova tabela pregleda pred
njegovim `on_key`. Tabele se združujejo navzdol po hierarhiji razredov; vezava podrazreda zmaga.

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

- **Opisi tipk** so zapisani z malimi črkami, modifikatorji v vrstnem redu `ctrl+alt+shift+super`; presledek je
  `space`, `+` je `plus`. Akord je zaporedje tipk, ločenih s presledkom: `"ctrl+k b"`. Opis, ki se ne more ujemati
  z nobeno tipko, je zavrnjen že ob ustvarjanju razreda.
- **Ukaz, ki ga nihče ne obravnava, je onemogočen**, tipka onemogočenega ukaza pa gre naprej, kot da ne bi bila
  vezana.
- **Odloča najbližji obravnavalnik.** Preglasite
  [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal), da poveste, zakaj ne (zatemnjen menijski
  ukaz ali element vrstice tipk to pokaže kot namig);
  [`enables()`](../../reference/navkit/widget.md#widgetenables) je `not refusal(...)`.
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) vrne `True`/`False` za preklopnik, kar meni
  pokaže s kljukico, in `None` za vse drugo.
- Te vrednosti izpeljite iz reaktivnega stanja: meniji in vrstica tipk jih sprašujejo ob vsaki sličici.

V oznakah je tabela blok `keys:` na korenu:

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## Tabela aplikacije

`Application.keys` se pregleda pred vsemi gradniki, za tipke, ki morajo delovati povsod, in **se umakne, dokler je
odprto modalno okno**. Lastni `on_key` aplikacije dobi tipko po tej tabeli in pred gradniki.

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

## Izvajanje ukaza iz kode

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) zahteva ukaz, kot da bi
bila pritisnjena njegova tipka; menijski ukazi in gumbi vrstice tipk kličejo prav to.
[`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) in
[`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) odgovorita na to, kar mora meni
prikazati.

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## Vrstica tipk

Navigatorjeva vrstica tipk je prebrana iz vezav: [`app.bindings()`](../../reference/navkit/app/input.md#inputbindings)
so vse tipke, ki z mesta, kjer je tipkovnica zdaj, zahtevajo kak ukaz, najbližje najprej.
[`key_label()`](../../reference/navkit/commands.md#key_label) zapiše tipko za prikaz,
[`key_for()`](../../reference/navkit/commands.md#key_for) pa najde tipko, ki izvede ukaz.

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

Vrstica tipk torej pokaže *F3 View* v celoti in *F4 Edit* zatemnjeno. Tipke, ki jih gradnik sprejme brez tabele
(presledek v seznamu, puščice v nekem načinu), ponudi vrstici tipk
[`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) kot pare `(label, caption)`. Vsak namig za tipko
sodi v vrstico tipk, nikoli v okvir okna.
