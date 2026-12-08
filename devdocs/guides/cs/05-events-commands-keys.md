<!-- source: 720aa5a61f92 -->
# Události, příkazy a klávesy

Vstup putuje dolů k widgetu s fokusem; vlastní události widgetu putují od něj nahoru. Příkaz je událost, o kterou
uživatel požádá klávesou, nabídkou nebo tlačítkem, ať je klávesnice kdekoli.

## Události a jejich obsluhy

[`Event`](../../reference/navkit/events.md#event) je zmrazená (frozen) dataclass. Jméno její obsluhy se odvozuje ze
jména třídy: odstraní se `Event`, zbytek se převede do snake_case a předřadí se `on_`.

| Událost | Obsluha |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (vaše) | `on_click` |
| `MakeDirectory` (příkaz) | `on_make_directory` |

Každá obsluha je `async def` a vrací `True`, když událost vyřídila.

## Vlastní události

Deklarujte událost, uveďte ji v atributu `emits` widgetu a vyšlete ji metodou
[`emit()`](../../reference/navkit/widget.md#widgetemit). Událost dostane nejprve sám widget, pak každý jeho předek a
nakonec aplikace; zastaví se u první obsluhy, která vrátí `True`.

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

Značkování napojuje událost potomka na metodu podle jeho id: `on_<id>_<event>` (viz [Jazyk `.nml`](07-nml-syntax.md)).

## Příkazy

[`Command`](../../reference/navkit/commands.md#command) je událost s `title` pro nabídky a řádek kláves. Vysílá se od
widgetu s fokusem směrem ven, takže **příkaz spustí nejbližší widget, který má obsluhu**, ať klávesu navázal kdokoli.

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

## Tabulky kláves

Atribut `keys` widgetu mapuje specifikace kláves na příkazy. Když klávesa dorazí k widgetu na cestě fokusu, hledá se
nejprve v jeho tabulce a teprve potom v jeho `on_key`. Tabulky se slučují směrem dolů po hierarchii tříd, přičemž
vyhrává přiřazení podtřídy.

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

- **Specifikace kláves** se píší malými písmeny, modifikátory v pořadí `ctrl+alt+shift+super`; mezerník je `space`,
  `+` je `plus`. Akord jsou klávesy oddělené mezerou: `"ctrl+k b"`. Specifikace, která nemůže odpovídat žádné klávese,
  je odmítnuta už při vytvoření třídy.
- **Příkaz, který nikdo neobsluhuje, je zakázaný**, a klávesa zakázaného příkazu propadne dál, jako by nebyla
  přiřazena.
- **Rozhoduje nejbližší obsluha.** Přepište
  [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal), aby řekla, proč ne (zašedlá položka nabídky
  nebo řádku kláves to zobrazí jako tooltip); [`enables()`](../../reference/navkit/widget.md#widgetenables) je
  `not refusal(...)`.
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) vrací `True`/`False` pro přepínač, který nabídka
  zobrazí jako zaškrtnutí; pro cokoli jiného `None`.
- Odvozujte je z reaktivního stavu: nabídky a řádek kláves se na ně ptají v každém snímku.

Ve značkování je tabulka blok `keys:` na kořeni:

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## Tabulka aplikace

`Application.keys` se prohledává dřív než kterýkoli widget, pro klávesy, které musí fungovat všude, a **ustoupí
stranou, dokud je otevřené modální okno**. Vlastní `on_key` aplikace vidí klávesu po této tabulce a před widgety.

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

## Spuštění příkazu z kódu

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) požádá o příkaz, jako by
byla stisknuta jeho klávesa; volají ji položky nabídek a tlačítka řádku kláves.
[`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) a
[`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) odpovídají na to, co potřebuje
zobrazit nabídka.

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## Řádek kláves

Řádek kláves Navigatoru se čte z přiřazení kláves:
[`app.bindings()`](../../reference/navkit/app/input.md#inputbindings) jsou všechny klávesy, které z místa, kde je
právě klávesnice, žádají o nějaký příkaz, nejbližší první. [`key_label()`](../../reference/navkit/commands.md#key_label)
zapíše klávesu k zobrazení a [`key_for()`](../../reference/navkit/commands.md#key_for) najde klávesu, která spouští
daný příkaz.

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

Řádek kláves tedy ukáže *F3 Zobraz* naplno a *F4 Uprav* zašedle. Klávesy, které widget přijímá bez tabulky (mezerník
v seznamu, šipky v nějakém režimu), nabízí řádku kláves metoda
[`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) jako dvojice `(label, caption)`. Každá nápověda
klávesy patří na řádek kláves, nikdy do rámu okna.
