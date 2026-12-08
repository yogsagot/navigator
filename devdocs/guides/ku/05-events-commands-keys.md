<!-- source: 720aa5a61f92 -->
# Bûyer, ferman û bişkojk

Têketin ber bi jêr ve diçe heta widgeta ku di fokusê de ye; bûyerên widgetekê yên xwe ji wê ber bi jor ve diçin.
Ferman bûyerek e ku bikarhêner bi bişkojkekê, menuyê an bişkojkeke diyalogê dixwaze, klavye li ku be jî.

## Bûyer û handlerên wan

[`Event`](../../reference/navkit/events.md#event) dataclasseke cemidî (frozen) ye. Navê handlerê (destgirê bûyeran)
wê ji navê class-ê tê derxistin: `Event` jê bike, yên mayî bike snake-case, `on_` bide pêşiyê.

| Bûyer | Handler |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (ya te) | `on_click` |
| `MakeDirectory` (fermanek) | `on_make_directory` |

Her handler `async def` e û gava bûyerê bi dawî kiribe `True` vedigerîne.

## Şandina bûyerên xwe

Bûyerê diyar bike, wê di `emits` a widgetê de binivîse, û bi
[`emit()`](../../reference/navkit/widget.md#widgetemit) wê bişîne. Bûyer pêşî diçe widgetê bi xwe, paşê her yek ji
bav û kalên wê, paşê sepanê, û li handlerê yekem ê ku `True` vegerîne disekine.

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

Nîşankirin (markup) bûyera zarokekê bi id-ya wê bi metodekê ve girê dide: `on_<id>_<event>` (binêre
[Zimanê `.nml`](07-nml-syntax.md)).

## Ferman

[`Command`](../../reference/navkit/commands.md#command) bûyerek e ku `title` a wê ji bo menu û rêza bişkojkan heye. Ew
ji widgeta di fokusê de ber bi derve tê şandin, ji ber vê **widgeta herî nêzîk a ku handlerê wê heye wê dimeşîne**,
kê bişkojk girê dabe jî.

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

## Tabloyên bişkojkan

`keys` a widgetekê danasînên bişkojkan (key spec) bi fermanan re dide hev. Gava bişkojkek digihîje widgetekê ku li
ser riya fokusê ye, berî `on_key` a wê li tabloya wê tê nêrîn. Tablo di hiyerarşiya class-an de ber bi jêr ve tên
hev, û girêdana subclass-ê (binçîn) bi ser dikeve.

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

- **Danasînên bişkojkan** bi tîpên biçûk in, guherker bi vê rêzê: `ctrl+alt+shift+super`; valahî `space` e, `+`
  jî `plus` e. Akord (chord) bişkojkên bi valahiyekê ji hev veqetandî ne: `"ctrl+k b"`. Danasîneke ku nikare li
  tu bişkojkê were, gava class tê afirandin tê redkirin.
- **Fermana ku kes wê bi dest naxe neçalak e**, û bişkojka fermaneke neçalak wekî ku ne girêdayî be derbas dibe.
- **Handlerê herî nêzîk biryarê dide.** [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal)
  override bike da ku bibêje çima na (tomareke menuyê an tomareke rêza bişkojkan a gewr wê wekî tooltip nîşan dide);
  [`enables()`](../../reference/navkit/widget.md#widgetenables) `not refusal(...)` e.
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) ji bo guhêrbarekê (toggle) `True`/`False`
  vedigerîne, ku menu wê wekî nîşanekê (tick) nîşan dide; ji bo her tiştekî din `None`.
- Van ji rewşa reaktîf bixwîne: menu û rêza bişkojkan di her çarçoveyê (frame) de wan dipirsin.

Di nîşankirinê de tablo bloka `keys:` e li ser root-ê:

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## Tabloya sepanê

`Application.keys` berî her widgetê tê şêwirîn, ji bo bişkojkên ku divê li her derê bixebitin, û **dema ku modalek
vekirî be xwe dide alî**. `on_key` a sepanê bi xwe bişkojkekê piştî wê tabloyê û berî widgetan dibîne.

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

## Meşandina fermanekê ji kodê

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) fermanekê dixwaze wekî
ku bişkojka wê hatibe pêlêkirin; tomarên menuyê û bişkojkên rêza bişkojkan wê bang dikin.
[`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) û
[`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) bersiva tiştê ku menu divê nîşan bide
didin.

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## Rêza bişkojkan

Rêza bişkojkan a Navigator ji girêdanan tê xwendin: [`app.bindings()`](../../reference/navkit/app/input.md#inputbindings)
her bişkojka ku ji cihê ku klavye niha lê ye fermanekê dixwaze ye, ya herî nêzîk pêşî.
[`key_label()`](../../reference/navkit/commands.md#key_label) bişkojkekê ji bo nîşandanê dinivîse, û
[`key_for()`](../../reference/navkit/commands.md#key_for) bişkojka ku fermanekê dimeşîne dibîne.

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

Bi vî awayî rêza bişkojkan *F3 View* bi tevahî û *F4 Edit* gewr nîşan dide. Bişkojkên ku widgetek bê tablo digire
(Space a lîsteyekê, tîrên modekê) ji aliyê [`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) ve wekî
cotên `(label, caption)` ji rêza bişkojkan re tên pêşkêşkirin. Her îşareteke bişkojkê (key hint) li ser rêza
bişkojkan e, qet ne di çarçoveya paceyekê de.
