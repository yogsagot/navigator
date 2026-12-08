<!-- source: 720aa5a61f92 -->
# Ngjarjet, komandat dhe tastet

Hyrja zbret deri te widget-i që ka fokusin; ngjarjet e vetë një widget-i ngjiten lart prej tij. Komanda është një
ngjarje që përdoruesi e kërkon me një tast, një meny ose një buton, kudo që të jetë tastiera.

## Ngjarjet dhe trajtuesit e tyre

Një [`Event`](../../reference/navkit/events.md#event) është një dataclass i ngrirë (frozen). Emri i trajtuesit të saj
del nga emri i klasës: hiqni `Event`, shkruajeni pjesën tjetër në snake_case dhe vendosni përpara `on_`.

| Ngjarja | Trajtuesi |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (e juaja) | `on_click` |
| `MakeDirectory` (një komandë) | `on_make_directory` |

Çdo trajtues është `async def` dhe kthen `True` kur e ka trajtuar ngjarjen.

## Ngjarjet tuaja

Deklaroni ngjarjen, shënojeni te `emits` i widget-it dhe lëshojeni me
[`emit()`](../../reference/navkit/widget.md#widgetemit). Ngjarja shkon te vetë widget-i, pastaj te secili paraardhës,
pastaj te aplikacioni, dhe ndalet te trajtuesi i parë që kthen `True`.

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

Shënjimi e lidh ngjarjen e një fëmije me një metodë sipas id-së së tij: `on_<id>_<event>` (shihni
[Gjuha `.nml`](07-nml-syntax.md)).

## Komandat

Një [`Command`](../../reference/navkit/commands.md#command) është një ngjarje me një `title` për menytë dhe shiritin e
tasteve. Ajo lëshohet nga widget-i me fokus drejt jashtë, kështu që **e ekzekuton widget-i më i afërt që ka
trajtuesin**, pavarësisht se kush e ka lidhur tastin.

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

## Tabelat e tasteve

`keys` i një widget-i lidh specifikimet e tasteve me komanda. Kur një tast arrin te një widget në shtegun e fokusit,
kërkohet në tabelën e tij përpara `on_key`. Tabelat bashkohen poshtë hierarkisë së klasave dhe fiton lidhja e
nënklasës.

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

- **Specifikimet e tasteve** shkruhen me shkronja të vogla, me modifikuesit në rendin `ctrl+alt+shift+super`; hapësira
  është `space`, `+` është `plus`. Një akord është tastet të ndara me një hapësirë: `"ctrl+k b"`. Një specifikim që
  nuk mund të përputhet me asnjë tast refuzohet kur krijohet klasa.
- **Një komandë që nuk e trajton askush është e çaktivizuar**, dhe tasti i një komande të çaktivizuar kalon tutje sikur
  të mos ishte i lidhur.
- **Vendos trajtuesi më i afërt.** Mbishkruani [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal)
  për të thënë pse jo (një zë menyje ose element i shiritit të tasteve i zbehur e shfaq si këshillë);
  [`enables()`](../../reference/navkit/widget.md#widgetenables) është `not refusal(...)`.
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) kthen `True`/`False` për një ndërprerës, që menyja
  e shfaq si shenjë; `None` për gjithçka tjetër.
- Lexojini këto nga gjendja reaktive: menytë dhe shiriti i tasteve i pyesin në çdo kuadër.

Në shënjim tabela është një bllok `keys:` te rrënja:

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## Tabela e aplikacionit

`Application.keys` konsultohet para çdo widget-i, për tastet që duhet të punojnë kudo, dhe **qëndron mënjanë sa
kohë që është hapur një dritare modale**. `on_key` i vetë aplikacionit e sheh një tast pas asaj tabele dhe para
widget-eve.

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

## Ekzekutimi i një komande nga kodi

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) kërkon një komandë sikur
të ishte shtypur tasti i saj; zërat e menysë dhe butonat e shiritit të tasteve e thërrasin atë.
[`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) dhe
[`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) përgjigjen për atë që i duhet menysë
të shfaqë.

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## Shiriti i tasteve

Shiriti i tasteve i Navigator lexohet nga lidhjet:
[`app.bindings()`](../../reference/navkit/app/input.md#inputbindings) janë të gjitha tastet që kërkojnë një komandë nga
vendi ku është tastiera tani, më i afërti i pari. [`key_label()`](../../reference/navkit/commands.md#key_label) e
shkruan një tast për t'u shfaqur, dhe [`key_for()`](../../reference/navkit/commands.md#key_for) gjen tastin që
ekzekuton një komandë.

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

Kështu shiriti i tasteve e shfaq *F3 Shiko* të plotë dhe *F4 Redakto* të zbehur. Tastet që një widget i merr pa
tabelë (Space i një liste, shigjetat e një regjimi) i ofrohen shiritit të tasteve nga
[`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) si çifte `(label, caption)`. Çdo këshillë tasti i
përket shiritit të tasteve, kurrë kornizës së një dritareje.
