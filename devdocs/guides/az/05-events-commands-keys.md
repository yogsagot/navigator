<!-- source: 720aa5a61f92 -->
# Hadisələr, əmrlər və düymələr

Daxil edilən məlumat fokuslu vidcetə qədər aşağı enir; vidcetin öz hadisələri isə ondan yuxarı qalxır. Əmr istifadəçinin düymə, menyu və ya düymə ilə istədiyi hadisədir və klaviaturanın harada olmasından asılı olmayaraq işləyir.

## Hadisələr və onların emalediciləri

[`Event`](../../reference/navkit/events.md#event) dondurulmuş (frozen) dataclass-dır. Onun emaledicisinin adı sinfin adından alınır: `Event` hissəsi atılır, qalanı snake_case yazılır və qarşısına `on_` əlavə olunur.

| Hadisə | Emaledici |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (sizinki) | `on_click` |
| `MakeDirectory` (əmr) | `on_make_directory` |

Hər emaledici `async def`-dir və hadisəni emal etdikdə `True` qaytarır.

## Öz hadisənizi göndərmək

Hadisəni elan edin, onu vidcetin `emits` siyahısına yazın və [`emit()`](../../reference/navkit/widget.md#widgetemit) ilə göndərin. Hadisə əvvəlcə vidcetin özünə, sonra hər bir əcdadına, sonra isə tətbiqə gedir və `True` qaytaran ilk emaledicidə dayanır.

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

Nişanlama (markup) uşaq vidcetin hadisəsini onun id-si ilə metoda bağlayır: `on_<id>_<event>` (bax: [`.nml` dili](07-nml-syntax.md)).

## Əmrlər

[`Command`](../../reference/navkit/commands.md#command) menyular və düymə zolağı üçün `title`-ı olan hadisədir. O, fokuslu vidcetdən xaricə doğru göndərilir, buna görə düyməni kimin təyin etməsindən asılı olmayaraq **emaledicisi olan ən yaxın vidcet onu icra edir**.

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

## Düymə cədvəlləri

Vidcetin `keys` atributu düymə spesifikasiyalarını əmrlərə uyğunlaşdırır. Düymə fokus yolundakı vidcetə çatdıqda, onun `on_key` metodundan əvvəl cədvəlinə baxılır. Cədvəllər sinif iyerarxiyası boyunca aşağı doğru birləşir və alt sinfin təyinatı üstün gəlir.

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

- **Düymə spesifikasiyaları** kiçik hərflərlə yazılır, modifikatorlar `ctrl+alt+shift+super` ardıcıllığındadır; boşluq `space`, `+` isə `plus` yazılır. Akkord (chord) boşluqla ayrılmış düymələrdir: `"ctrl+k b"`. Heç bir düyməyə uyğun gələ bilməyən spesifikasiya sinif yaradılarkən rədd edilir.
- **Heç kimin emal etmədiyi əmr deaktivdir**, deaktiv əmrin düyməsi isə təyin olunmamış kimi keçib gedir.
- **Ən yaxın emaledici qərar verir.** Səbəbini bildirmək üçün [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal) metodunu yenidən təyin edin (boz rəngdə göstərilən menyu bəndi və ya düymə zolağının elementi onu ipucu kimi göstərir); [`enables()`](../../reference/navkit/widget.md#widgetenables) `not refusal(...)` deməkdir.
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) açar-söndürən (toggle) üçün `True`/`False` qaytarır və menyu bunu işarə kimi göstərir; qalan hər şey üçün `None` qaytarır.
- Bunları reaktiv vəziyyətdən oxuyun: menyular və düymə zolağı onları hər kadrda soruşur.

Nişanlamada cədvəl kök elementdəki `keys:` blokudur:

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## Tətbiqin cədvəli

`Application.keys` istənilən yerdə işləməli olan düymələr üçün hər hansı vidcetdən əvvəl yoxlanılır və **modal pəncərə açıq olanda kənara çəkilir**. Tətbiqin öz `on_key` metodu düyməni bu cədvəldən sonra, vidcetlərdən isə əvvəl görür.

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

## Əmri koddan icra etmək

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) əmri sanki onun düyməsi basılıbmış kimi istəyir; menyu bəndləri və düymə zolağının düymələri onu çağırır. [`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) və [`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) menyunun göstərməli olduğu şeyə cavab verir.

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## Düymə zolağı

Navigator-un düymə zolağı təyinatlardan oxunur: [`app.bindings()`](../../reference/navkit/app/input.md#inputbindings) klaviaturanın hazırda olduğu yerdən əmr istəyən bütün düymələrdir, ən yaxını birinci. [`key_label()`](../../reference/navkit/commands.md#key_label) düyməni göstərmək üçün yazır, [`key_for()`](../../reference/navkit/commands.md#key_for) isə əmri icra edən düyməni tapır.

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

Beləliklə, düymə zolağı *F3 Bax* bəndini tam, *F4 Düzəlt* bəndini isə boz göstərir. Vidcetin cədvəlsiz qəbul etdiyi düymələri (siyahının Space düyməsi, rejimin oxları) [`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) düymə zolağına `(label, caption)` cütləri kimi təklif edir. Hər düymə ipucunun yeri düymə zolağıdır, heç vaxt pəncərənin çərçivəsi deyil.
