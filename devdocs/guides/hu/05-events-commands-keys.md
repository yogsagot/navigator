<!-- source: 720aa5a61f92 -->
# Események, parancsok és billentyűk

A bemenet lefelé halad a fókuszban lévő widgetig; egy widget saját eseményei tőle felfelé haladnak. A parancs olyan
esemény, amelyet a felhasználó kér, billentyűvel, menüből vagy gombbal, bárhol is legyen éppen a billentyűzet.

## Események és kezelőik

Az [`Event`](../../reference/navkit/events.md#event) egy fagyasztott (frozen) dataclass. A kezelő nevét az osztály
nevéből képezzük: le kell vágni az `Event` végződést, a maradékot snake_case alakra hozni, és elé tenni az `on_`
előtagot.

| Esemény | Kezelő |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (saját) | `on_click` |
| `MakeDirectory` (egy parancs) | `on_make_directory` |

Minden kezelő `async def`, és `True` értéket ad vissza, ha elintézte az eseményt.

## Saját események kibocsátása

Deklarálja az eseményt, sorolja fel a widget `emits` listájában, és bocsássa ki az
[`emit()`](../../reference/navkit/widget.md#widgetemit) hívással. Az esemény először magához a widgethez jut, majd
sorban minden őséhez, végül az alkalmazáshoz, és az első olyan kezelőnél megáll, amely `True` értéket ad vissza.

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

A jelölés egy gyermek eseményét az azonosítója alapján köti egy metódushoz: `on_<id>_<event>` (lásd
[A `.nml` nyelv](07-nml-syntax.md)).

## Parancsok

A [`Command`](../../reference/navkit/commands.md#command) olyan esemény, amelynek van `title` mezője a menük és a
billentyűsor számára. A fókuszban lévő widgettől kifelé bocsátódik ki, így **a parancsot a legközelebbi olyan widget
futtatja, amelynek van rá kezelője**, függetlenül attól, ki kötötte a billentyűt.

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

## Billentyűtáblák

Egy widget `keys` attribútuma billentyűleírásokat rendel parancsokhoz. Amikor egy billentyű eljut egy, a fókuszúton
lévő widgethez, előbb a widget táblájában keresi a rendszer, és csak azután hívja az `on_key` metódusát. A táblák az
osztályhierarchián lefelé egyesülnek, ütközéskor az alosztály hozzárendelése nyer.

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

- A **billentyűleírások** kisbetűsek, a módosítók sorrendje `ctrl+alt+shift+super`; a szóköz `space`, a `+` pedig
  `plus`. Az akkord szóközzel elválasztott billentyűk sora: `"ctrl+k b"`. Az osztály létrehozásakor a rendszer
  elutasítja azt a leírást, amely egyetlen billentyűre sem illeszkedhet.
- **Az a parancs, amelyet senki sem kezel, le van tiltva**, és a letiltott parancs billentyűje úgy halad tovább,
  mintha nem volna hozzárendelve.
- **A legközelebbi kezelő dönt.** Írja felül a
  [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal) metódust, hogy megmondja, miért nem (egy
  szürkített menüpont vagy billentyűsor-elem ezt eszköztippként mutatja);
  az [`enables()`](../../reference/navkit/widget.md#widgetenables) értéke `not refusal(...)`.
- A [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) egy kapcsoló esetén `True`/`False` értéket ad
  vissza, amit a menü pipaként jelenít meg; minden más esetben `None` értéket.
- Ezeket reaktív állapotból olvassa ki: a menük és a billentyűsor minden képkockánál lekérdezik őket.

Jelölésben a tábla a gyökér `keys:` blokkja:

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## Az alkalmazás táblája

Az `Application.keys` táblát a rendszer minden widget előtt megnézi; ez azoknak a billentyűknek a helye, amelyeknek
mindenhol működniük kell, és **félreáll, amíg egy modális widget látszik**. Az alkalmazás saját `on_key` metódusa e
tábla után, de a widgetek előtt kapja meg a billentyűt.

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

## Parancs futtatása kódból

A [`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) úgy kér egy parancsot,
mintha megnyomták volna a billentyűjét; a menüpontok és a billentyűsor gombjai ezt hívják.
A [`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) és a
[`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) megválaszolja, amit egy menünek
mutatnia kell.

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## A billentyűsor

A Navigator billentyűsora a hozzárendelésekből olvasható ki: az
[`app.bindings()`](../../reference/navkit/app/input.md#inputbindings) minden olyan billentyűt visszaad, amely onnan
kér parancsot, ahol a billentyűzet éppen van, a legközelebbivel kezdve.
A [`key_label()`](../../reference/navkit/commands.md#key_label) megjelenítésre írja ki egy billentyű nevét, a
[`key_for()`](../../reference/navkit/commands.md#key_for) pedig megkeresi azt a billentyűt, amely egy parancsot
futtat.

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

Így a billentyűsor az *F3 View* elemet teljes fénnyel, az *F4 Edit* elemet szürkítve mutatja. Azokat a billentyűket,
amelyeket egy widget tábla nélkül fogad (egy lista szóköze, egy üzemmód nyílbillentyűi), a
[`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) ajánlja fel a billentyűsornak `(label, caption)`
párokként. Minden billentyűtipp a billentyűsorra való, soha nem egy ablak keretébe.
