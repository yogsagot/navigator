<!-- source: 720aa5a61f92 -->
# Իրադարձություններ, հրամաններ և ստեղներ

Մուտքն իջնում է դեպի ֆոկուսում գտնվող վիջեթը, իսկ վիջեթի սեփական իրադարձությունները բարձրանում են նրանից վեր։ Հրամանն իրադարձություն է, որը օգտատերը պահանջում է ստեղնով, մենյուով կամ կոճակով, որտեղ էլ որ լինի ստեղնաշարը։

## Իրադարձություններ և դրանց մշակիչներ

[`Event`](../../reference/navkit/events.md#event) իրադարձությունը սառեցված (frozen) dataclass է։ Նրա մշակիչի անունը ստացվում է դասի անունից. հեռացրեք `Event` վերջավորությունը, մնացածը գրեք snake case ձևով և առջևից ավելացրեք `on_`։

| Իրադարձություն | Մշակիչ |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (ձերը) | `on_click` |
| `MakeDirectory` (հրաման) | `on_make_directory` |

Յուրաքանչյուր մշակիչ `async def` է և վերադարձնում է `True`, երբ իրադարձությունը մշակել է։

## Սեփական իրադարձությունների արձակում

Հայտարարեք իրադարձությունը, նշեք այն վիջեթի `emits` ցուցակում և արձակեք [`emit()`](../../reference/navkit/widget.md#widgetemit) մեթոդով։ Իրադարձությունը գնում է նախ հենց վիջեթին, ապա նրա յուրաքանչյուր նախնուն, ապա հավելվածին և կանգ է առնում առաջին մշակիչի վրա, որը վերադարձնում է `True`։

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

Նշագրումը երեխայի իրադարձությունը մեթոդին կապում է նրա id-ով. `on_<id>_<event>` (տե՛ս [`.nml` լեզուն](07-nml-syntax.md))։

## Հրամաններ

Հրամանը ([`Command`](../../reference/navkit/commands.md#command)) իրադարձություն է, որն ունի `title` մենյուների և ստեղների գոտու համար։ Այն արձակվում է ֆոկուսում գտնվող վիջեթից դեպի դուրս, ուստի **այն կատարում է մշակիչ ունեցող ամենամոտ վիջեթը**, անկախ նրանից, թե ով է կցել ստեղնը։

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

## Ստեղների աղյուսակներ

Վիջեթի `keys` աղյուսակը ստեղների նկարագրերը (key spec) համապատասխանեցնում է հրամաններին։ Երբ ստեղնը հասնում է ֆոկուսի ճանապարհին գտնվող վիջեթին, նախ փնտրվում է նրա աղյուսակում, և միայն հետո՝ նրա `on_key` մեթոդում։ Աղյուսակները միաձուլվում են դասերի հիերարխիայով ներքև, և ենթադասի կցումը հաղթում է։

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

- **Ստեղների նկարագրերը** գրվում են փոքրատառերով, մոդիֆիկատորները՝ `ctrl+alt+shift+super` հերթականությամբ. բացատը `space` է, `+` նշանը՝ `plus`։ Ակորդը (chord) բացատով բաժանված ստեղներ են. `"ctrl+k b"`։ Նկարագիրը, որը չի կարող համընկնել որևէ ստեղնի, մերժվում է դասի ստեղծման պահին։
- **Հրամանը, որը ոչ ոք չի մշակում, անջատված է**, իսկ անջատված հրամանի ստեղնն անցնում է առաջ, կարծես կցված չլինի։
- **Որոշում է ամենամոտ մշակիչը։** Վերասահմանեք [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal) մեթոդը՝ պատճառն ասելու համար (մոխրագույն մենյուի կետը կամ ստեղների գոտու տարրը այն ցույց է տալիս որպես հուշում). [`enables()`](../../reference/navkit/widget.md#widgetenables) մեթոդը `not refusal(...)` է։
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) մեթոդը փոխարկիչի (toggle) համար վերադարձնում է `True`/`False`, որը մենյուն ցույց է տալիս որպես նշում, իսկ մնացած ամեն ինչի համար՝ `None`։
- Կարդացեք դրանք ռեակտիվ վիճակից. մենյուներն ու ստեղների գոտին դրանք հարցնում են ամեն կադրում։

Նշագրման մեջ աղյուսակը արմատի `keys:` բլոկն է.

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## Հավելվածի աղյուսակը

`Application.keys` աղյուսակը ստուգվում է ցանկացած վիջեթից առաջ՝ այն ստեղների համար, որոնք պետք է աշխատեն ամենուր, և **մի կողմ է քաշվում, քանի դեռ մոդալ պատուհան է բաց**։ Հավելվածի սեփական `on_key` մեթոդը ստեղնը տեսնում է այդ աղյուսակից հետո և վիջեթներից առաջ։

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

## Հրամանի գործարկում կոդից

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) մեթոդը պահանջում է հրամանն այնպես, կարծես նրա ստեղնը սեղմված լիներ. մենյուի կետերն ու ստեղների գոտու կոճակները կանչում են այն։ [`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) և [`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) մեթոդները պատասխանում են այն, ինչ մենյուին պետք է ցուցադրելու համար։

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## Ստեղների գոտին

Navigator-ի ստեղների գոտին կարդացվում է կցումներից. [`app.bindings()`](../../reference/navkit/app/input.md#inputbindings) մեթոդը տալիս է բոլոր ստեղները, որոնք պահանջում են հրաման այնտեղից, որտեղ հիմա ստեղնաշարն է, ամենամոտից սկսած։ [`key_label()`](../../reference/navkit/commands.md#key_label) ֆունկցիան ստեղնը գրում է ցուցադրելու համար, իսկ [`key_for()`](../../reference/navkit/commands.md#key_for) ֆունկցիան գտնում է այն ստեղնը, որը գործարկում է հրամանը։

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

Այսպիսով ստեղների գոտում *F3 View* տարրը ցուցադրվում է լիարժեք, իսկ *F4 Edit* տարրը՝ մոխրագույն։ Այն ստեղները, որոնք վիջեթն ընդունում է առանց աղյուսակի (ցուցակի Space ստեղնը, որևէ ռեժիմի սլաքները), ստեղների գոտուն առաջարկվում են [`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) մեթոդով՝ որպես `(label, caption)` զույգեր։ Ստեղնի յուրաքանչյուր հուշում տեղ ունի ստեղների գոտում, երբեք՝ պատուհանի շրջանակում։
