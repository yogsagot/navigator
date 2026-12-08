<!-- source: 720aa5a61f92 -->
# Hodisalar, buyruqlar va tugmalar

Kiritish fokusdagi vidjetgacha pastga tushadi; vidjetning oʻz hodisalari undan yuqoriga koʻtariladi. Buyruq --
foydalanuvchi klaviatura tugmasi, menyu yoki tugma orqali soʻraydigan hodisa, klaviatura qayerda boʻlishidan qatʼi nazar.

## Hodisalar va ularning ishlovchilari

[`Event`](../../reference/navkit/events.md#event) -- oʻzgarmas (frozen) dataclass. Uning ishlovchisi nomi sinf
nomidan kelib chiqadi: `Event` qismini olib tashlang, qolganini snake_case koʻrinishiga keltiring va oldiga `on_`
qoʻshing.

| Hodisa | Ishlovchi |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (sizniki) | `on_click` |
| `MakeDirectory` (buyruq) | `on_make_directory` |

Har bir ishlovchi `async def` boʻladi va hodisani bajarib boʻlganda `True` qaytaradi.

## Oʻz hodisangizni chiqarish

Hodisani eʼlon qiling, uni vidjetning `emits` roʻyxatiga kiriting va
[`emit()`](../../reference/navkit/widget.md#widgetemit) bilan chiqaring. Hodisa avval vidjetning oʻziga, soʻng
har bir ajdodiga, keyin ilovaga boradi va `True` qaytargan birinchi ishlovchida toʻxtaydi.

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

Belgilash tili bola vidjet hodisasini uning id si boʻyicha metodga ulaydi: `on_<id>_<event>`
([`.nml` tili](07-nml-syntax.md) haqida qarang).

## Buyruqlar

[`Command`](../../reference/navkit/commands.md#command) -- menyular va tugmalar satri uchun `title` ga ega hodisa.
U fokusdagi vidjetdan tashqariga qarab chiqariladi, shuning uchun tugmani kim biriktirganidan qatʼi nazar,
**uni ishlovchisi bor eng yaqin vidjet bajaradi**.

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

## Tugmalar jadvallari

Vidjetning `keys` atributi tugma spetsifikatsiyalarini buyruqlarga moslaydi. Tugma fokus yoʻlidagi vidjetga
yetib kelganda, uning `on_key` metodidan oldin jadvali qaraladi. Jadvallar sinf ierarxiyasi boʻylab pastga qarab
birlashadi, bunda quyi sinfning biriktirishi ustun keladi.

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

- **Tugma spetsifikatsiyalari** kichik harflarda yoziladi, modifikatorlar `ctrl+alt+shift+super` tartibida;
  boʻsh joy `space`, `+` esa `plus` deb yoziladi. Akkord -- boʻsh joy bilan ajratilgan tugmalar: `"ctrl+k b"`.
  Hech bir tugmaga mos kela olmaydigan spetsifikatsiya sinf yaratilayotganda rad etiladi.
- **Hech kim ishlov bermaydigan buyruq oʻchirilgan boʻladi**, oʻchirilgan buyruqning tugmasi esa biriktirilmagandek
  pastga oʻtib ketadi.
- **Qarorni eng yaqin ishlovchi qabul qiladi.** Nega boʻlmasligini aytish uchun
  [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal) ni qayta aniqlang (kulrang menyu bandi
  yoki tugmalar satri bandi buni maslahat sifatida koʻrsatadi);
  [`enables()`](../../reference/navkit/widget.md#widgetenables) bu `not refusal(...)`.
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) almashtirgich uchun `True`/`False`
  qaytaradi, menyu uni belgi sifatida koʻrsatadi; boshqa hamma narsa uchun `None`.
- Bularni reaktiv holatdan oʻqing: menyular va tugmalar satri ularni har kadrda soʻraydi.

Belgilash tilida jadval ildiz elementdagi `keys:` blokidir:

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## Ilovaning jadvali

`Application.keys` har qanday vidjetdan oldin, istalgan joyda ishlashi kerak boʻlgan tugmalar uchun qaraladi va
**modal oyna ochiq turganda chetga chiqadi**. Ilovaning oʻz `on_key` metodi tugmani shu jadvaldan keyin va
vidjetlardan oldin koʻradi.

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

## Buyruqni koddan ishga tushirish

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) buyruqni xuddi uning
tugmasi bosilgandek soʻraydi; menyu bandlari va tugmalar satri tugmachalari uni chaqiradi.
[`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) va
[`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) menyu nimani koʻrsatishi
kerakligiga javob beradi.

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## Tugmalar satri

Navigator tugmalar satri biriktirishlardan oʻqiladi:
[`app.bindings()`](../../reference/navkit/app/input.md#inputbindings) -- klaviatura hozir turgan joydan buyruq
soʻraydigan barcha tugmalar, eng yaqini birinchi. [`key_label()`](../../reference/navkit/commands.md#key_label)
tugmani koʻrsatish uchun yozadi, [`key_for()`](../../reference/navkit/commands.md#key_for) esa buyruqni ishga
tushiradigan tugmani topadi.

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

Shunday qilib, tugmalar satri *F3 View* ni toʻliq, *F4 Edit* ni esa kulrang koʻrsatadi. Vidjet jadvalsiz qabul
qiladigan tugmalarni (roʻyxatning Space tugmasi, rejimning strelkalari)
[`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) tugmalar satriga `(label, caption)` juftliklari
sifatida taklif qiladi. Har bir tugma maslahati oyna ramkasida emas, tugmalar satrida turishi kerak.
