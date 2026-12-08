<!-- source: 720aa5a61f92 -->
# Gertaerak, komandoak eta teklak

Sarrera fokua duen widgeteraino jaisten da; widget baten gertaera propioak hartatik gora igotzen dira. Komando bat
erabiltzaileak tekla, menu edo botoi baten bidez eskatzen duen gertaera bat da, teklatua non dagoen ere.

## Gertaerak eta haien kudeatzaileak

[`Event`](../../reference/navkit/events.md#event) klasea dataclass izoztu (frozen) bat da. Kudeatzailearen izena
klasearen izenetik ateratzen da: kendu `Event`, idatzi gainerakoa snake_case erara, eta jarri `on_` aurrean.

| Gertaera | Kudeatzailea |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (zurea) | `on_click` |
| `MakeDirectory` (komando bat) | `on_make_directory` |

Kudeatzaile oro `async def` da, eta `True` itzultzen du gertaera tratatu duenean.

## Zure gertaerak igortzea

Deklaratu gertaera, zerrendatu widgetaren `emits` atributuan, eta igorri
[`emit()`](../../reference/navkit/widget.md#widgetemit) metodoarekin. Gertaera lehenik widgetari berari iristen zaio,
gero arbaso bakoitzari eta gero aplikazioari, eta `True` itzultzen duen lehen kudeatzailean gelditzen da.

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

Markaketak haur baten gertaera metodo bati lotzen dio haren id-aren bidez: `on_<id>_<event>` (ikus
[`.nml` lengoaia](07-nml-syntax.md)).

## Komandoak

[`Command`](../../reference/navkit/commands.md#command) klasea menuetarako eta tekla-barrarako `title` bat duen
gertaera bat da. Fokua duen widgetetik kanpora igortzen da; beraz, **kudeatzailea duen widget hurbilenak exekutatzen
du**, tekla edonork lotu duela ere.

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

## Tekla-taulak

Widget baten `keys` atributuak tekla-zehaztapenak komandoekin lotzen ditu. Tekla bat fokuaren bideko widget batera
iristen denean, haren taula begiratzen da haren `on_key` metodoa baino lehen. Taulak klase-hierarkian behera batzen
dira, eta azpiklasearen loturak irabazten du.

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

- **Tekla-zehaztapenak** minuskulaz idazten dira, modifikatzaileak `ctrl+alt+shift+super` ordenan; zuriunea `space`
  da, eta `+` ikurra `plus`. Akorde (chord) bat hutsune batez bereizitako teklak dira: `"ctrl+k b"`. Inongo
  teklarekin bat egin ezin duen zehaztapena baztertu egiten da klasea sortzean.
- **Inork kudeatzen ez duen komandoa desgaituta dago**, eta desgaitutako komando baten tekla aurrera igarotzen da,
  lotu gabe balego bezala.
- **Kudeatzaile hurbilenak erabakitzen du.** Gainidatzi
  [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal) zergatik ez den esateko (menuko edo
  tekla-barrako elementu grisatu batek argibide gisa erakusten du);
  [`enables()`](../../reference/navkit/widget.md#widgetenables) `not refusal(...)` da.
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) metodoak `True`/`False` itzultzen du aldagailu
  (toggle) batentzat, eta menuak marka gisa erakusten du; `None` beste edozertarako.
- Irakurri hauek egoera erreaktibotik: menuek eta tekla-barrak fotograma bakoitzean galdetzen diete.

Markaketan taula erroko `keys:` bloke bat da:

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## Aplikazioaren taula

`Application.keys` edozein widget baino lehen kontsultatzen da, edonon ibili behar duten teklentzat, eta **alde
batera geratzen da modal bat irekita dagoen bitartean**. Aplikazioaren beraren `on_key` metodoak taula horren ondoren
eta widgeten aurretik ikusten du tekla.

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

## Komando bat kodetik exekutatzea

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) metodoak komando bat
eskatzen du, haren tekla sakatu izan balitz bezala; menu-elementuek eta tekla-barrako botoiek hari deitzen diote.
[`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) eta
[`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) metodoek menu batek erakutsi behar
duenari erantzuten diote.

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## Tekla-barra

Navigator-en tekla-barra loturetatik irakurtzen da:
[`app.bindings()`](../../reference/navkit/app/input.md#inputbindings) teklatua orain dagoen lekutik komando bat
eskatzen duen tekla oro da, hurbilena lehenik. [`key_label()`](../../reference/navkit/commands.md#key_label) funtzioak
tekla bat erakusteko moduan idazten du, eta [`key_for()`](../../reference/navkit/commands.md#key_for) funtzioak komando
bat exekutatzen duen tekla aurkitzen du.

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

Beraz, tekla-barrak *F3 Ikusi* osorik erakusten du, eta *F4 Editatu* grisatuta. Widget batek taularik gabe hartzen
dituen teklak (zerrenda baten Space, modu baten geziak)
[`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) metodoak eskaintzen dizkio tekla-barrari,
`(label, caption)` bikote gisa. Tekla-iradokizun orok tekla-barran du lekua, inoiz ez leiho baten markoan.
