<!-- source: 720aa5a61f92 -->
# Mga event, utos at key

Bumababa ang input hanggang sa widget na may focus; umaakyat naman mula rito ang sariling mga event ng isang widget.
Ang utos ay isang event na hinihiling ng user, sa pamamagitan ng key, menu o button, saanman naroon ang keyboard.

## Mga event at ang kanilang mga handler

Ang [`Event`](../../reference/navkit/events.md#event) ay isang frozen dataclass. Kinukuha ang pangalan ng handler nito
mula sa pangalan ng class: alisin ang `Event`, gawing snake-case ang natitira, at lagyan ng `on_` sa unahan.

| Event | Handler |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (sa iyo) | `on_click` |
| `MakeDirectory` (isang utos) | `on_make_directory` |

Bawat handler ay `async def` at nagbabalik ng `True` kapag naasikaso na nito ang event.

## Pag-emit ng sarili mong event

Ideklara ang event, ilista ito sa `emits` ng widget, at i-emit ito gamit ang [`emit()`](../../reference/navkit/widget.md#widgetemit).
Napupunta ang event sa widget mismo, pagkatapos sa bawat ninuno nito, pagkatapos sa application, at humihinto sa
unang handler na nagbabalik ng `True`.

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

Ikinakabit ng markup ang event ng isang anak sa isang method ayon sa id nito: `on_<id>_<event>` (tingnan ang
[Ang wikang `.nml`](07-nml-syntax.md)).

## Mga utos

Ang [`Command`](../../reference/navkit/commands.md#command) ay isang event na may `title` para sa mga menu at sa key
bar. Ine-emit ito mula sa widget na may focus papalabas, kaya **ang pinakamalapit na widget na may handler ang
nagpapatakbo nito**, sinuman ang nag-bind ng key.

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

## Mga key table

Iniuugnay ng `keys` ng isang widget ang mga key spec sa mga utos. Kapag umabot ang isang key sa isang widget na nasa
focus path, hinahanap muna ito sa table nito bago sa `on_key` nito. Pinagsasama ang mga table pababa sa class
hierarchy, at ang binding ng subclass ang nananaig.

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

- **Ang mga key spec** ay nasa maliliit na titik, at ang mga modifier ay nasa ayos na `ctrl+alt+shift+super`; ang
  space ay `space`, ang `+` ay `plus`. Ang chord ay mga key na pinaghihiwalay ng puwang: `"ctrl+k b"`. Tinatanggihan
  ang isang spec na hindi tutugma sa anumang key sa sandaling malikha ang class.
- **Naka-disable ang utos na walang humahawak**, at ang key ng naka-disable na utos ay lumulusot na parang walang
  binding.
- **Ang pinakamalapit na handler ang nagpapasya.** I-override ang
  [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal) para sabihin kung bakit hindi (ipinapakita ito
  bilang tooltip ng naka-gray na item ng menu o ng key bar);
  ang [`enables()`](../../reference/navkit/widget.md#widgetenables) ay `not refusal(...)`.
- Nagbabalik ang [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) ng `True`/`False` para sa isang
  toggle, na ipinapakita ng menu bilang tsek; `None` para sa anupaman.
- Basahin ang mga ito mula sa reactive state: tinatanong sila ng mga menu at ng key bar sa bawat frame.

Sa markup, ang table ay isang `keys:` block sa root:

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## Ang table ng application

Kinokonsulta ang `Application.keys` bago ang anumang widget, para sa mga key na dapat gumana saanman, at **tumatabi
ito habang may modal na nakabukas**. Nakikita ng sariling `on_key` ng application ang isang key pagkatapos ng table
na iyon at bago ang mga widget.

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

## Pagpapatakbo ng utos mula sa code

Humihiling ang [`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) ng isang utos
na parang pinindot ang key nito; tinatawag ito ng mga item ng menu at ng mga button ng key bar.
Sinasagot ng [`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) at ng
[`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) ang kailangang ipakita ng isang menu.

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## Ang key bar

Binabasa ang key bar ng Navigator mula sa mga binding: ang
[`app.bindings()`](../../reference/navkit/app/input.md#inputbindings) ay bawat key na humihiling ng utos mula sa
kinaroroonan ngayon ng keyboard, ang pinakamalapit ang una.
Isinusulat ng [`key_label()`](../../reference/navkit/commands.md#key_label) ang isang key para ipakita, at hinahanap ng
[`key_for()`](../../reference/navkit/commands.md#key_for) ang key na nagpapatakbo ng isang utos.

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

Kaya ipinapakita ng key bar ang *F3 View* nang buo at ang *F4 Edit* nang naka-gray. Ang mga key na tinatanggap ng
isang widget nang walang table (ang Space ng isang listahan, ang mga arrow ng isang mode) ay iniaalok sa key bar ng
[`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) bilang mga pares na `(label, caption)`. Bawat key
hint ay nasa key bar, hindi kailanman sa frame ng isang window.
