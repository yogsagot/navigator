<!-- source: 720aa5a61f92 -->
# Wakalar, buýruklar we düwmeler

Girizme fokusdaky widjete çenli aşak düşýär; widjetiň öz wakalary bolsa ondan ýokaryk galýar. Buýruk ulanyjynyň
klawiaturadaky düwme, menýu ýa-da ekrandaky düwme arkaly soraýan wakasydyr, klawiatura nirede bolsa-da.

## Wakalar we olaryň işleýjileri

[`Event`](../../reference/navkit/events.md#event) üýtgedip bolmaýan (frozen) dataclass-dyr. Onuň işleýjisiniň ady
klasyň adyndan alynýar: `Event` aýrylýar, galany snake_case görnüşine geçirilýär we başyna `on_` goşulýar.

| Waka | Işleýji |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (siziňki) | `on_click` |
| `MakeDirectory` (buýruk) | `on_make_directory` |

Her işleýji `async def` bolup, wakany işläp bolanda `True` gaýtarýar.

## Öz wakalaryňyzy ibermek

Wakany yglan ediň, ony widjetiň `emits` sanawyna goşuň we [`emit()`](../../reference/navkit/widget.md#widgetemit)
bilen iberiň. Waka ilki widjetiň özüne, soň her ata-babasyna, soňra programma barýar we `True` gaýtaran ilkinji
işleýjide togtaýar.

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

Belgileme çagaň wakasyny id-si boýunça metoda birikdirýär: `on_<id>_<event>` ([`.nml` dili](07-nml-syntax.md)
serediň).

## Buýruklar

[`Command`](../../reference/navkit/commands.md#command) menýular we düwme zolagy üçin `title`-y bolan wakadyr. Ol
fokusdaky widjetden daşaryk iberilýär, şonuň üçin düwmäni kim baglan bolsa-da, **işleýjisi bolan iň ýakyn widjet ony
ýerine ýetirýär**.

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

## Düwme tablisalary

Widjetiň `keys`-i düwme spesifikasiýalaryny buýruklar bilen baglaýar. Düwme fokus ýolundaky widjete ýetende, onuň
`on_key`-inden öň tablisasyna seredilýär. Tablisalar klas iýerarhiýasy boýunça aşak birleşýär, kiçi klasyň baglamasy
üstün çykýar.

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

- **Düwme spesifikasiýalary** kiçi harplar bilen ýazylýar, modifikatorlar `ctrl+alt+shift+super` tertibinde; boşluk
  `space`, `+` bolsa `plus`. Akkord boşluk bilen bölünen düwmelerdir: `"ctrl+k b"`. Hiç bir düwmä gabat gelip bilmejek
  spesifikasiýa klas döredilende ret edilýär.
- **Hiç kimiň işlemeýän buýrugy öçürilendir**, öçürilen buýrugyň düwmesi bolsa baglanmadyk ýaly ötüp gidýär.
- **Iň ýakyn işleýji karar berýär.** Näme üçin bolmaýandygyny aýtmak üçin
  [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal) metodyny täzeden kesgitläň (çal reňkli menýu
  elementi ýa-da düwme zolagynyň elementi ony gysga kömek hökmünde görkezýär);
  [`enables()`](../../reference/navkit/widget.md#widgetenables) `not refusal(...)` bolýar.
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) geçiriji üçin `True`/`False` gaýtarýar, menýu
  ony belgi bilen görkezýär; başga zatlar üçin `None`.
- Bulary reaktiw ýagdaýdan okaň: menýular we düwme zolagy olary her kadrda soraýar.

Belgilemede tablisa kökdäki `keys:` blokudyr:

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## Programmanyň tablisasy

`Application.keys` islendik ýerde işlemeli düwmeler üçin islendik widjetden öň gözden geçirilýär we **modal penjire
açyk wagty bir gyra çekilýär**. Programmanyň öz `on_key`-i düwmäni şol tablisadan soň we widjetlerden öň görýär.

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

## Buýrugy koddan işletmek

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) buýrugy edil düwmesi
basylan ýaly soraýar; menýu elementleri we düwme zolagynyň düwmeleri ony çagyrýar.
[`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) we
[`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) menýunyň görkezmeli zatlaryna jogap
berýär.

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## Düwme zolagy

Navigator-yň düwme zolagy baglamalardan okalýar: [`app.bindings()`](../../reference/navkit/app/input.md#inputbindings)
klawiaturanyň häzir duran ýerinden buýruk soraýan ähli düwmelerdir, iň ýakyny birinji.
[`key_label()`](../../reference/navkit/commands.md#key_label) düwmäni görkezmek üçin ýazýar,
[`key_for()`](../../reference/navkit/commands.md#key_for) bolsa buýrugy işledýän düwmäni tapýar.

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

Şeýlelikde düwme zolagy *F3 Gör* elementini doly, *F4 Düzet* elementini bolsa çal reňkde görkezýär. Widjetiň
tablisasyz alýan düwmeleri (sanawyň Space-i, bir režimiň ok düwmeleri)
[`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) arkaly `(label, caption)` jübütleri hökmünde düwme
zolagyna hödürlenýär. Her düwme maslahaty düwme zolagynda bolmaly, hiç haçan penjiräniň çarçuwasynda däl.
