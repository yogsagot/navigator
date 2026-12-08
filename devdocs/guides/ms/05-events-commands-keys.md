<!-- source: 720aa5a61f92 -->
# Peristiwa, arahan dan kekunci

Input bergerak turun ke widget yang mempunyai fokus; peristiwa widget itu sendiri bergerak naik daripadanya. Arahan
ialah peristiwa yang diminta oleh pengguna, melalui kekunci, menu atau butang, di mana-mana sahaja papan kekunci
berada.

## Peristiwa dan pengendalinya

[`Event`](../../reference/navkit/events.md#event) ialah dataclass beku (frozen). Nama pengendalinya diterbitkan daripada
nama kelas: buang `Event`, tukar bakinya kepada snake_case, dan tambah awalan `on_`.

| Peristiwa | Pengendali |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (milik anda) | `on_click` |
| `MakeDirectory` (satu arahan) | `on_make_directory` |

Setiap pengendali ialah `async def` dan mengembalikan `True` apabila ia telah menguruskan peristiwa itu.

## Memancarkan peristiwa sendiri

Isytiharkan peristiwa itu, senaraikannya dalam `emits` widget, dan pancarkannya dengan
[`emit()`](../../reference/navkit/widget.md#widgetemit). Peristiwa itu pergi kepada widget itu sendiri, kemudian kepada
setiap leluhurnya, kemudian kepada aplikasi, dan berhenti pada pengendali pertama yang mengembalikan `True`.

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

Penanda mengikat peristiwa anak kepada kaedah melalui id anak itu: `on_<id>_<event>` (lihat
[Bahasa `.nml`](07-nml-syntax.md)).

## Arahan

[`Command`](../../reference/navkit/commands.md#command) ialah peristiwa dengan `title` untuk menu dan bar kekunci. Ia
dipancarkan dari widget yang mempunyai fokus ke arah luar, jadi **widget terdekat yang mempunyai pengendali itulah
yang menjalankannya**, tidak kira siapa yang mengikat kekuncinya.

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

## Jadual kekunci

`keys` sesebuah widget memetakan spesifikasi kekunci kepada arahan. Apabila kekunci sampai ke widget pada laluan
fokus, jadualnya dirujuk sebelum `on_key`nya. Jadual digabungkan menuruni hierarki kelas, dan ikatan subkelas
menang.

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

- **Spesifikasi kekunci** ditulis dalam huruf kecil, dengan pengubah suai mengikut urutan `ctrl+alt+shift+super`;
  ruang ialah `space`, `+` ialah `plus`. Kord ialah beberapa kekunci yang dipisahkan oleh ruang kosong: `"ctrl+k b"`.
  Spesifikasi yang tidak mungkin sepadan dengan sebarang kekunci ditolak semasa kelas dicipta.
- **Arahan yang tidak dikendalikan oleh sesiapa dilumpuhkan**, dan kekunci arahan yang dilumpuhkan diteruskan
  seolah-olah tidak diikat.
- **Pengendali terdekat yang menentukan.** Tindih [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal)
  untuk menyatakan sebabnya (item menu atau item bar kekunci yang dikelabukan menunjukkannya sebagai petua alat);
  [`enables()`](../../reference/navkit/widget.md#widgetenables) ialah `not refusal(...)`.
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) mengembalikan `True`/`False` untuk togol, yang
  ditunjukkan oleh menu sebagai tanda semak; `None` untuk yang lain.
- Bacalah nilai-nilai ini daripada keadaan reaktif: menu dan bar kekunci menanyakannya pada setiap bingkai.

Dalam penanda, jadual itu ialah blok `keys:` pada akar:

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## Jadual aplikasi

`Application.keys` dirujuk sebelum mana-mana widget, untuk kekunci yang mesti berfungsi di mana-mana sahaja, dan
**ia mengalah semasa kotak dialog modal dipaparkan**. `on_key` aplikasi sendiri menerima kekunci selepas jadual itu
dan sebelum widget.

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

## Menjalankan arahan daripada kod

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) meminta arahan seolah-olah
kekuncinya telah ditekan; item menu dan butang bar kekunci memanggilnya.
[`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) dan
[`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) menjawab apa yang perlu ditunjukkan
oleh menu.

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## Bar kekunci

Bar kekunci Navigator dibaca daripada ikatan: [`app.bindings()`](../../reference/navkit/app/input.md#inputbindings)
ialah setiap kekunci yang meminta arahan dari tempat papan kekunci berada sekarang, yang terdekat dahulu.
[`key_label()`](../../reference/navkit/commands.md#key_label) mengeja kekunci untuk paparan, dan
[`key_for()`](../../reference/navkit/commands.md#key_for) mencari kekunci yang menjalankan sesuatu arahan.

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

Jadi bar kekunci menunjukkan *F3 View* sepenuhnya dan *F4 Edit* dikelabukan. Kekunci yang diterima oleh widget tanpa
jadual (`Space` sebuah senarai, anak panah sesuatu mod) ditawarkan kepada bar kekunci oleh
[`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) sebagai pasangan `(label, caption)`. Setiap petunjuk
kekunci tempatnya pada bar kekunci, tidak sekali-kali dalam bingkai tetingkap.
