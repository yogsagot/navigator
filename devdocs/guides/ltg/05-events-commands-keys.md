<!-- source: 720aa5a61f92 -->
# Nūtykumi, komandys i tausteni

Īvade īt zamuok da lūgreikam, kuram ir fokuss; paša lūgreika nūtykumi īt nu juo augšup. Komanda ir nūtykums, kuru
lītuotuojs prosa ar tausteni, izvieļni voi pogu, lai kur tūmā breidī ir klaviatura.

## Nūtykumi i jūs apstruoduotuoji

[`Event`](../../reference/navkit/events.md#event) ir nūsaļdāta (frozen) datu klase. Juos apstruoduotuoja vuords
izīt nu klasis vuorda: nūjemit `Event`, puorejū pīrakstit snake_case i prīškā pīlikit `on_`.

| Nūtykums | Apstruoduotuojs |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (jiusu) | `on_click` |
| `MakeDirectory` (komanda) | `on_make_directory` |

Kotrs apstruoduotuojs ir `async def` i atdūd `True`, kod nūtykums ir apstruoduots.

## Sovu nūtykumu izsyuteišona

Deklarejit nūtykumu, īrokstit jū lūgreika `emits` sarokstā i izsyutit jū ar
[`emit()`](../../reference/navkit/widget.md#widgetemit). Nūtykums tyka da paša lūgreika, tod da kotra juo prīškguojēja,
tod da lītuotnis i apsastuoj pi pyrmuo apstruoduotuoja, kurs atdūd `True`.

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

Īzeimēšona sasaista bārna nūtykumu ar metodi piec juo id: `on_<id>_<event>` (verīs [Volūda `.nml`](07-nml-syntax.md)).

## Komandys

[`Command`](../../reference/navkit/commands.md#command) ir nūtykums ar `title` izvieļnem i taustenu joslai. Jei tyka
izsyuteita nu lūgreika ar fokusu iz uoru, tuoleļ **jū izpylda tyvuokais lūgreiks ar apstruoduotuoju**, vīnolga, kurs
pīsaistejs tausteni.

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

## Taustenu tabulys

Lūgreika `keys` pīkuortoj taustenu aprakstim komandys. Kod tausteņs tyka da lūgreika fokusa ceļā, vyspyrms tyka
meklāts juo tabulā i tik piec tam izsaukts juo `on_key`. Tabulys apvīnojās pa klasu hierarhiju zamuok, i uzvar
apakšklasis pīsaiste.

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

- **Taustenu apraksti** ir mozajuos burtuos, modifikatori kuortā `ctrl+alt+shift+super`; atstarpe ir `space`, `+` ir
  `plus`. Akords ir tausteni, atdaleiti ar atstarpi: `"ctrl+k b"`. Aprakstu, kurs navar saīt ni ar vīnu tausteni,
  atraida jau klasis radeišonys breidī.
- **Komanda, kuru nivīns naapstruoduoj, ir napīejama**, i napīejamys komandys tausteņs īt tuoļuok, kai kod tys
  nabyutu pīsaistejs.
- **Izšķir tyvuokais apstruoduotuojs.** Puorrakstit [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal),
  kab pasaceitu, kuopēc na (palākais izvieļnis īraksts voi taustenu joslys īraksts tū ruoda kai padūmu);
  [`enables()`](../../reference/navkit/widget.md#widgetenables) ir `not refusal(...)`.
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) atdūd `True`/`False` puorslēdzam, kuru izvieļne
  ruoda ar kežeiti; `None` vysam cytam.
- Lasit tūs nu reaktiva stuovūkļa: izvieļnis i taustenu josla jūs prosa kotrā kadrā.

Īzeimēšonā tabula ir `keys:` bloks saknē:

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## Lītuotnis tabula

`Application.keys` tyka puorsavārts pyrma kotra lūgreika, tim tausteņim, kurim juodorbojās vysur, i **stuov molā,
kamār ir atvārts modals lūgs**. Lītuotnis pošys `on_key` redz tausteni piec ituos tabulys i pyrma lūgreikim.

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

## Komandys palaišona nu koda

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) prosa komandu tai, kai kod
byutu nūspīsts juos tausteņs; izvieļnis īraksti i taustenu joslys pogys jū sauc.
[`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) i
[`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) atbiļd, kū izvieļnei vajag ruodeit.

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## Taustenu josla

Navigatora taustenu josla tyka nūlasūta nu pīsaistem: [`app.bindings()`](../../reference/navkit/app/input.md#inputbindings)
ir vysi tausteni, kuri prosa komandu nu tuos vītys, kur klaviatura ir pošlaik, tyvuokī pyrmī.
[`key_label()`](../../reference/navkit/commands.md#key_label) pīroksta tausteni ruodeišonai, a
[`key_for()`](../../reference/navkit/commands.md#key_for) atrūn tausteni, kurs palaiž komandu.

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

Tai taustenu josla ruoda *F3 View* pylnā i *F4 Edit* palāku. Tausteņus, kurus lūgreiks jam bez tabulys (saroksta Space,
režima bultys), taustenu joslai pīduovoj [`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) kai puors
`(label, caption)`. Kotrs taustenu padūms pīdar taustenu joslai, nikod na lūga ramei.
