<!-- source: 720aa5a61f92 -->
# Udalosti, príkazy a klávesy

Vstup putuje nadol k widgetu, ktorý má fokus; vlastné udalosti widgetu putujú od neho nahor. Príkaz je udalosť, ktorú
si používateľ vyžiada klávesom, ponukou alebo tlačidlom, nech je klávesnica kdekoľvek.

## Udalosti a ich obsluhy

[`Event`](../../reference/navkit/events.md#event) je nemenná (frozen) dataclass. Meno jej obsluhy sa odvodí z mena
triedy: odstráňte `Event`, zvyšok prepíšte v snake_case a pridajte pred neho `on_`.

| Udalosť | Obsluha |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (vaša) | `on_click` |
| `MakeDirectory` (príkaz) | `on_make_directory` |

Každá obsluha je `async def` a vráti `True`, keď udalosť vybavila.

## Vysielanie vlastných udalostí

Deklarujte udalosť, uveďte ju v `emits` widgetu a vyšlite ju metódou
[`emit()`](../../reference/navkit/widget.md#widgetemit). Udalosť ide najprv samotnému widgetu, potom každému predkovi
a nakoniec aplikácii a zastaví sa pri prvej obsluhe, ktorá vráti `True`.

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

Značkovanie pripojí udalosť potomka k metóde podľa jeho id: `on_<id>_<event>` (pozri [Jazyk `.nml`](07-nml-syntax.md)).

## Príkazy

[`Command`](../../reference/navkit/commands.md#command) je udalosť s `title` pre ponuky a lištu klávesov. Vysiela sa
od widgetu s fokusom smerom von, takže **spustí ho najbližší widget, ktorý má obsluhu**, nech kláves priradil
ktokoľvek.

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

## Tabuľky klávesov

`keys` widgetu priraďuje špecifikáciám klávesov príkazy. Keď kláves dorazí k widgetu na ceste fokusu, najprv sa
hľadá v jeho tabuľke a až potom ide do jeho `on_key`. Tabuľky sa zlučujú smerom nadol po hierarchii tried a vyhráva
priradenie podtriedy.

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

- **Špecifikácie klávesov** sa píšu malými písmenami, modifikátory v poradí `ctrl+alt+shift+super`; medzerník je
  `space`, `+` je `plus`. Akord sú klávesy oddelené medzerou: `"ctrl+k b"`. Špecifikácia, ktorej nemôže zodpovedať
  žiadny kláves, sa odmietne už pri vytvorení triedy.
- **Príkaz, ktorý nikto neobsluhuje, je zakázaný**, a kláves zakázaného príkazu prepadne ďalej, akoby nebol
  priradený.
- **Rozhoduje najbližšia obsluha.** Prepíšte [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal),
  aby povedala, prečo nie (sivá položka ponuky alebo lišty klávesov to ukáže ako bublinovú nápovedu);
  [`enables()`](../../reference/navkit/widget.md#widgetenables) je `not refusal(...)`.
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) vracia `True`/`False` pre prepínač, ktorý ponuka
  zobrazí ako značku začiarknutia; pre všetko ostatné `None`.
- Čítajte ich z reaktívneho stavu: ponuky a lišta klávesov sa ich pýtajú v každej snímke.

V značkovaní je tabuľka blok `keys:` na koreni:

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## Tabuľka aplikácie

`Application.keys` sa prezerá pred akýmkoľvek widgetom, pre klávesy, ktoré musia fungovať všade, a **ustúpi, kým je
otvorené modálne okno**. Vlastná `on_key` aplikácie dostane kláves po tejto tabuľke a pred widgetmi.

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

## Spustenie príkazu z kódu

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) si vyžiada príkaz, akoby
bol stlačený jeho kláves; volajú ju položky ponuky a tlačidlá lišty klávesov.
[`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) a
[`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) odpovedajú na to, čo ponuka potrebuje
zobraziť.

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## Lišta klávesov

Lišta klávesov Navigatora sa číta z priradení: [`app.bindings()`](../../reference/navkit/app/input.md#inputbindings)
sú všetky klávesy, ktoré si vyžiadajú príkaz z miesta, kde je práve klávesnica, najbližšie ako prvé.
[`key_label()`](../../reference/navkit/commands.md#key_label) napíše kláves na zobrazenie a
[`key_for()`](../../reference/navkit/commands.md#key_for) nájde kláves, ktorý spúšťa príkaz.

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

Lišta klávesov teda ukáže *F3 View* celé a *F4 Edit* sivé. Klávesy, ktoré widget prijíma bez tabuľky (medzerník
v zozname, šípky v niektorom režime), ponúka lište klávesov metóda
[`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) ako dvojice `(label, caption)`. Každá nápoveda ku
klávesu patrí na lištu klávesov, nikdy do rámu okna.
