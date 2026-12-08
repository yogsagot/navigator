<!-- source: 720aa5a61f92 -->
# Sündmused, käsud ja klahvid

Sisend liigub allapoole fookuses oleva vidinani; vidina enda sündmused liiguvad sealt ülespoole. Käsk on sündmus,
mida kasutaja küsib klahvi, menüü või nupuga, ükskõik kus klaviatuur parajasti on.

## Sündmused ja nende käsitlejad

[`Event`](../../reference/navkit/events.md#event) on külmutatud (frozen) andmeklass. Selle käsitleja nimi tuletatakse
klassi nimest: eemaldage `Event`, kirjutage ülejäänu snake_case-kujul ja lisage ette `on_`.

| Sündmus | Käsitleja |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (teie oma) | `on_click` |
| `MakeDirectory` (käsk) | `on_make_directory` |

Iga käsitleja on `async def` ja tagastab `True`, kui on sündmusega tegelenud.

## Oma sündmuste saatmine

Deklareerige sündmus, lisage see vidina `emits` loendisse ja saatke see
[`emit()`](../../reference/navkit/widget.md#widgetemit) abil teele. Sündmus jõuab vidinale endale, seejärel igale
selle eellasele, siis rakendusele ning peatub esimese käsitleja juures, mis tagastab `True`.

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

Märgistus seob alamvidina sündmuse meetodiga selle id kaudu: `on_<id>_<event>` (vt [`.nml`-keel](07-nml-syntax.md)).

## Käsud

[`Command`](../../reference/navkit/commands.md#command) on sündmus, millel on `title` menüüde ja klahviriba jaoks. See
saadetakse fookuses olevast vidinast väljapoole, nii et **käsu täidab lähim vidin, millel on käsitleja**, ükskõik kes
klahvi sidus.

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

## Klahvitabelid

Vidina `keys` seob klahvikirjeldused käskudega. Kui klahv jõuab fookuse teel oleva vidinani, otsitakse seda enne
vidina `on_key` meetodit selle tabelist. Tabelid liidetakse klassihierarhias allapoole, kusjuures alamklassi seos
võidab.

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

- **Klahvikirjeldused** on väiketähtedega, modifikaatorid järjekorras `ctrl+alt+shift+super`; tühik on `space`,
  `+` on `plus`. Akord on tühikuga eraldatud klahvid: `"ctrl+k b"`. Kirjeldus, mis ei saa ühegi klahviga sobida,
  lükatakse klassi loomisel tagasi.
- **Käsk, mida keegi ei käsitle, on keelatud**, ja keelatud käsu klahv kukub läbi, nagu poleks see seotud.
- **Otsustab lähim käsitleja.** Kirjutage üle [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal), et
  öelda, miks mitte (hallina näidatud menüükäsk või klahviriba element näitab seda kohtspikrina);
  [`enables()`](../../reference/navkit/widget.md#widgetenables) on `not refusal(...)`.
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) tagastab lüliti puhul `True`/`False`, mida menüü
  näitab linnukesena; kõige muu puhul `None`.
- Lugege neid reaktiivsest olekust: menüüd ja klahviriba küsivad neid igas kaadris.

Märgistuses on tabel juurplokis `keys:` plokk:

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## Rakenduse tabel

`Application.keys` vaadatakse läbi enne ühtki vidinat, klahvide jaoks, mis peavad töötama kõikjal, ja **see astub
kõrvale, kui avatud on modaalne aken**. Rakenduse enda `on_key` näeb klahvi pärast seda tabelit ja enne vidinaid.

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

## Käsu käivitamine koodist

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) küsib käsku nii, nagu
oleks vajutatud selle klahvi; menüükäsud ja klahviriba nupud kutsuvad seda.
[`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) ja
[`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) vastavad sellele, mida menüü peab
näitama.

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## Klahviriba

Navigatori klahviriba loetakse seostest: [`app.bindings()`](../../reference/navkit/app/input.md#inputbindings) on iga
klahv, mis küsib käsku sealt, kus klaviatuur praegu on, lähim enne.
[`key_label()`](../../reference/navkit/commands.md#key_label) kirjutab klahvi näitamiseks välja ja
[`key_for()`](../../reference/navkit/commands.md#key_for) leiab klahvi, mis käsu käivitab.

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

Nii näitab klahviriba *F3 View* täielikult ja *F4 Edit* hallina. Klahvid, mida vidin võtab vastu ilma tabelita
(loendi Space, mõne režiimi nooled), pakub klahviribale
[`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) paaridena `(label, caption)`. Iga klahvivihje kuulub
klahviribale, mitte kunagi akna raami.
