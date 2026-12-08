<!-- source: 720aa5a61f92 -->
# Atburðir, skipanir og lyklar

Inntak fer niður til viðmótshlutans sem hefur fókus; eigin atburðir viðmótshluta fara upp frá honum. Skipun er
atburður sem notandinn biður um, með lykli, valmynd eða hnappi, hvar sem lyklaborðið er.

## Atburðir og meðhöndlarar þeirra

[`Event`](../../reference/navkit/events.md#event) er frosinn gagnaklasi (frozen dataclass). Nafn meðhöndlarans er
leitt af nafni klasans: fjarlægðu `Event`, skrifaðu afganginn í snake_case og settu `on_` framan við.

| Atburður | Meðhöndlari |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (þinn eigin) | `on_click` |
| `MakeDirectory` (skipun) | `on_make_directory` |

Sérhver meðhöndlari er `async def` og skilar `True` þegar hann hefur afgreitt atburðinn.

## Að senda eigin atburði

Skilgreindu atburðinn, tilgreindu hann í `emits` viðmótshlutans og sendu hann með
[`emit()`](../../reference/navkit/widget.md#widgetemit). Atburðurinn fer til viðmótshlutans sjálfs, síðan til hvers
forföður hans og loks til forritsins, og stöðvast við fyrsta meðhöndlarann sem skilar `True`.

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

Ívafið tengir atburð barns við aðferð eftir auðkenni þess: `on_<id>_<event>` (sjá
[Málið `.nml`](07-nml-syntax.md)).

## Skipanir

[`Command`](../../reference/navkit/commands.md#command) er atburður með `title` fyrir valmyndir og lyklastikuna.
Hann er sendur frá viðmótshlutanum sem hefur fókus og út á við, svo að **næsti viðmótshluti sem á meðhöndlarann
framkvæmir hann**, hver sem tengdi lykilinn.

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

## Lyklatöflur

`keys` viðmótshluta varpar lyklalýsingum á skipanir. Þegar lykill kemur að viðmótshluta á fókusleiðinni er flett upp
í töflu hans á undan `on_key` hans. Töflurnar sameinast niður eftir klasastigveldinu og tenging undirklasans ræður.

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

- **Lyklalýsingar** eru í lágstöfum, breytilyklar í röðinni `ctrl+alt+shift+super`; bil er `space`, `+` er `plus`.
  Lyklaruna er lyklar aðskildir með bili: `"ctrl+k b"`. Lýsingu sem getur ekki átt við neinn lykil er hafnað þegar
  klasinn er búinn til.
- **Skipun sem enginn meðhöndlar er óvirk**, og lykill óvirkrar skipunar fer áfram eins og hann væri ótengdur.
- **Næsti meðhöndlari ræður.** Yfirskrifaðu
  [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal) til að segja hvers vegna ekki (grátt atriði í
  valmynd eða á lyklastiku sýnir það sem sprettiábendingu);
  [`enables()`](../../reference/navkit/widget.md#widgetenables) er `not refusal(...)`.
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) skilar `True`/`False` fyrir víxlrofa, sem
  valmynd sýnir sem hak; `None` fyrir allt annað.
- Lestu þetta úr hvarfgjörnu ástandi: valmyndir og lyklastikan spyrja um það í hverjum ramma.

Í ívafi er taflan `keys:`-bálkur á rótinni:

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## Tafla forritsins

Flett er upp í `Application.keys` á undan öllum viðmótshlutum, fyrir lykla sem verða að virka alls staðar, og hún
**víkur meðan svargluggi er opinn (modal)**. Eigið `on_key` forritsins sér lykil á eftir þeirri töflu og á undan
viðmótshlutunum.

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

## Að keyra skipun úr kóða

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) biður um skipun eins og
ýtt hefði verið á lykil hennar; valmyndaratriði og hnappar lyklastikunnar kalla á það.
[`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) og
[`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) svara því sem valmynd þarf að sýna.

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## Lyklastikan

Lyklastika Navigator er lesin af tengingunum:
[`app.bindings()`](../../reference/navkit/app/input.md#inputbindings) er sérhver lykill sem biður um skipun þaðan sem
lyklaborðið er núna, sá næsti fyrst. [`key_label()`](../../reference/navkit/commands.md#key_label) stafar lykil til
sýnis og [`key_for()`](../../reference/navkit/commands.md#key_for) finnur lykilinn sem keyrir skipun.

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

Lyklastika sýnir því *F3 View* fullum stöfum og *F4 Edit* grátt. Lykla sem viðmótshluti tekur við án töflu (Space í
lista, örvar í tilteknum ham) býður hann lyklastikunni með
[`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) sem pör `(label, caption)`. Sérhver lyklaábending á
heima á lyklastikunni, aldrei í ramma glugga.
