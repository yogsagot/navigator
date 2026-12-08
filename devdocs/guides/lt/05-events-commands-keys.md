<!-- source: 720aa5a61f92 -->
# Įvykiai, komandos ir klavišai

Įvestis keliauja žemyn iki valdiklio, kuris turi fokusą; paties valdiklio įvykiai keliauja nuo jo aukštyn. Komanda yra
įvykis, kurio naudotojas paprašo klavišu, meniu ar mygtuku, kad ir kur būtų klaviatūra.

## Įvykiai ir jų apdorojimo funkcijos

[`Event`](../../reference/navkit/events.md#event) yra nekintamas (frozen) dataclass. Jo apdorojimo funkcijos (handler)
vardas išvedamas iš klasės vardo: atmeskite `Event`, likusią dalį užrašykite snake_case ir pridėkite priešdėlį `on_`.

| Įvykis | Apdorojimo funkcija |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (jūsų) | `on_click` |
| `MakeDirectory` (komanda) | `on_make_directory` |

Kiekviena apdorojimo funkcija yra `async def` ir grąžina `True`, kai įvykį apdorojo.

## Savi įvykiai

Aprašykite įvykį, įtraukite jį į valdiklio `emits` ir siųskite jį per
[`emit()`](../../reference/navkit/widget.md#widgetemit). Įvykis patenka pačiam valdikliui, tada kiekvienam jo protėviui,
tada programai ir sustoja ties pirmąja apdorojimo funkcija, kuri grąžina `True`.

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

Žymėjime vaiko įvykis susiejamas su metodu pagal vaiko id: `on_<id>_<event>` (žr. [Kalba `.nml`](07-nml-syntax.md)).

## Komandos

[`Command`](../../reference/navkit/commands.md#command) yra įvykis su `title` meniu ir klavišų juostai. Jis siunčiamas
nuo valdiklio, turinčio fokusą, į išorę, todėl **komandą vykdo artimiausias valdiklis, turintis apdorojimo funkciją**,
kad ir kas būtų priskyręs klavišą.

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

## Klavišų lentelės

Valdiklio `keys` susieja klavišų aprašus su komandomis. Kai klavišas pasiekia valdiklį fokuso kelyje, pirmiausia
ieškoma jo lentelėje, o tik tada kviečiamas jo `on_key`. Lentelės sujungiamos žemyn klasių hierarchija, ir laimi
poklasio priskyrimas.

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

- **Klavišų aprašai** rašomi mažosiomis raidėmis, modifikatoriai tokia tvarka: `ctrl+alt+shift+super`; tarpas yra
  `space`, `+` yra `plus`. Akordas yra tarpu atskirti klavišai: `"ctrl+k b"`. Aprašas, kuris negali atitikti jokio
  klavišo, atmetamas kuriant klasę.
- **Komanda, kurios niekas neapdoroja, yra išjungta**, o išjungtos komandos klavišas praleidžiamas toliau, tarsi būtų
  nepriskirtas.
- **Sprendžia artimiausia apdorojimo funkcija.** Perrašykite
  [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal), kad pasakytumėte, kodėl ne (pilkas meniu
  punktas ar klavišų juostos elementas tai rodo kaip paaiškinimą);
  [`enables()`](../../reference/navkit/widget.md#widgetenables) yra `not refusal(...)`.
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) jungikliui grąžina `True`/`False`, ką meniu rodo
  varnele; visam kitam -- `None`.
- Skaitykite šias reikšmes iš reaktyviosios būsenos: meniu ir klavišų juosta jų klausia kiekviename kadre.

Žymėjime lentelė yra šakninio bloko `keys:` blokas:

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## Programos lentelė

`Application.keys` tikrinama prieš bet kurį valdiklį -- tai klavišams, kurie turi veikti visur, -- ir **pasitraukia, kol
atidarytas modalinis langas**. Pačios programos `on_key` klavišą gauna po šios lentelės ir prieš valdiklius.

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

## Komandos vykdymas iš kodo

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) paprašo komandos taip, tarsi
būtų paspaustas jos klavišas; ją kviečia meniu punktai ir klavišų juostos mygtukai.
[`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) ir
[`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) atsako, ką meniu turi parodyti.

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## Klavišų juosta

Navigator klavišų juosta sudaroma iš priskyrimų: [`app.bindings()`](../../reference/navkit/app/input.md#inputbindings)
yra visi klavišai, kurie prašo komandos iš ten, kur dabar yra klaviatūra, artimiausi pirmi.
[`key_label()`](../../reference/navkit/commands.md#key_label) užrašo klavišą rodymui, o
[`key_for()`](../../reference/navkit/commands.md#key_for) randa klavišą, kuris vykdo komandą.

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

Taigi klavišų juosta rodo *F3 View* įprastai, o *F4 Edit* -- pilkai. Klavišus, kuriuos valdiklis priima be lentelės
(sąrašo Space, režimo rodykles), klavišų juostai siūlo
[`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) kaip poras `(label, caption)`. Kiekviena klavišo
užuomina priklauso klavišų juostai, niekada ne lango rėmeliui.
