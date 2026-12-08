<!-- source: 720aa5a61f92 -->
# Matukio, amri na vitufe

Ingizo husafiri chini hadi kwenye wijeti inayolengwa; matukio ya wijeti yenyewe husafiri juu kutoka kwake. Amri ni tukio ambalo mtumiaji huliomba, kwa kitufe cha kibodi, menyu au kitufe cha kisanduku, popote kibodi ilipo.

## Matukio na vishughulikiaji vyake

[`Event`](../../reference/navkit/events.md#event) ni dataclass iliyogandishwa (frozen). Jina la kishughulikiaji chake hutokana na jina la darasa: ondoa `Event`, geuza kilichobaki kuwa snake_case, kisha weka `on_` mbele.

| Tukio | Kishughulikiaji |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (lako) | `on_click` |
| `MakeDirectory` (amri) | `on_make_directory` |

Kila kishughulikiaji ni `async def` na hurudisha `True` kinapokuwa kimelishughulikia tukio.

## Kutoa matukio yako mwenyewe

Tangaza tukio, liorodheshe katika `emits` ya wijeti, na ulitoe kwa [`emit()`](../../reference/navkit/widget.md#widgetemit). Tukio huenda kwanza kwa wijeti yenyewe, kisha kwa kila mzazi wake kwa zamu, kisha kwa programu, na husimama kwenye kishughulikiaji cha kwanza kinachorudisha `True`.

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

Markup huunganisha tukio la mtoto na mbinu kupitia id yake: `on_<id>_<event>` (tazama [Lugha ya `.nml`](07-nml-syntax.md)).

## Amri

[`Command`](../../reference/navkit/commands.md#command) ni tukio lenye `title` kwa ajili ya menyu na upau wa vitufe. Hutolewa kuanzia wijeti inayolengwa kuelekea nje, kwa hiyo **wijeti iliyo karibu zaidi yenye kishughulikiaji ndiyo huitekeleza**, bila kujali ni nani aliyefunga kitufe.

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

## Majedwali ya vitufe

`keys` ya wijeti huoanisha maelezo ya vitufe (key specs) na amri. Kitufe kinapofika kwenye wijeti iliyo kwenye njia ya lengo, jedwali lake hutazamwa kabla ya `on_key` yake. Majedwali huunganishwa kufuata mfuatano wa madarasa, na ufungaji wa darasa dogo hushinda.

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

- **Maelezo ya vitufe** huandikwa kwa herufi ndogo, na virekebishaji (modifiers) kwa mpangilio `ctrl+alt+shift+super`; nafasi ni `space`, `+` ni `plus`. Chord ni vitufe vilivyotenganishwa kwa nafasi: `"ctrl+k b"`. Maelezo yasiyoweza kulingana na kitufe chochote hukataliwa darasa linapoundwa.
- **Amri ambayo hakuna anayeishughulikia imezimwa**, na kitufe cha amri iliyozimwa hupita kana kwamba hakijafungwa.
- **Kishughulikiaji kilicho karibu zaidi ndicho huamua.** Batilisha (override) [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal) ili kueleza kwa nini amri haiwezi kutekelezwa (kipengee cha menyu au cha upau wa vitufe kilichofifishwa huonyesha sababu hiyo kama kidokezo); [`enables()`](../../reference/navkit/widget.md#widgetenables) ni `not refusal(...)`.
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) hurudisha `True`/`False` kwa swichi (toggle), ambayo menyu huionyesha kama alama ya tiki; `None` kwa kingine chochote.
- Visome hivi kutoka kwa hali tendaji (reactive): menyu na upau wa vitufe huviuliza kila fremu.

Katika markup jedwali ni kizuizi (block) cha `keys:` kwenye mzizi (root):

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## Jedwali la programu

`Application.keys` hutazamwa kabla ya wijeti yoyote, kwa vitufe vinavyopaswa kufanya kazi popote, na **hukaa kando wakati modal iko wazi**. `on_key` ya programu yenyewe huona kitufe baada ya jedwali hilo na kabla ya wijeti.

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

## Kutekeleza amri kutoka kwa msimbo

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) huomba amri kana kwamba kitufe chake kimebonyezwa; vipengee vya menyu na vitufe vya upau wa vitufe huiita. [`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) na [`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) hujibu kile ambacho menyu inahitaji kuonyesha.

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## Upau wa vitufe

Upau wa vitufe wa Navigator husomwa kutoka kwa ufungaji: [`app.bindings()`](../../reference/navkit/app/input.md#inputbindings) ni kila kitufe kinachoomba amri kutoka mahali kibodi ilipo sasa, kilicho karibu zaidi kwanza. [`key_label()`](../../reference/navkit/commands.md#key_label) huandika kitufe kwa ajili ya kuonyeshwa, na [`key_for()`](../../reference/navkit/commands.md#key_for) hupata kitufe kinachotekeleza amri.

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

Kwa hiyo upau wa vitufe huonyesha *F3 View* kikamilifu na *F4 Edit* kikiwa kimefifishwa. Vitufe ambavyo wijeti huchukua bila jedwali (Space ya orodha, mishale ya hali fulani) hupendekezwa kwa upau wa vitufe na [`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) kama jozi za `(label, caption)`. Kila kidokezo cha kitufe ni cha upau wa vitufe, kamwe si cha fremu ya dirisha.
