<!-- source: 720aa5a61f92 -->
# Peristiwa, perintah dan tombol

Masukan mengalir turun ke widget yang memegang fokus; peristiwa milik widget sendiri mengalir naik darinya. Perintah adalah peristiwa yang diminta pengguna, lewat tombol, menu, atau tombol layar, di mana pun keyboard sedang berada.

## Peristiwa dan handler-nya

[`Event`](../../reference/navkit/events.md#event) adalah dataclass beku (frozen). Nama handler-nya diturunkan dari nama kelas: buang `Event`, ubah sisanya ke snake_case, lalu beri awalan `on_`.

| Peristiwa | Handler |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (milik Anda) | `on_click` |
| `MakeDirectory` (sebuah perintah) | `on_make_directory` |

Setiap handler adalah `async def` dan mengembalikan `True` bila sudah menangani peristiwa itu.

## Memancarkan peristiwa sendiri

Deklarasikan peristiwanya, cantumkan di `emits` milik widget, lalu pancarkan dengan [`emit()`](../../reference/navkit/widget.md#widgetemit). Peristiwa itu sampai ke widget itu sendiri, lalu ke setiap leluhurnya, lalu ke aplikasi, dan berhenti pada handler pertama yang mengembalikan `True`.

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

Markup menghubungkan peristiwa milik anak ke sebuah metode melalui id-nya: `on_<id>_<event>` (lihat [Bahasa `.nml`](07-nml-syntax.md)).

## Perintah

[`Command`](../../reference/navkit/commands.md#command) adalah peristiwa yang memiliki `title` untuk menu dan bilah tombol. Perintah dipancarkan dari widget yang memegang fokus ke arah luar, sehingga **widget terdekat yang memiliki handler-nya yang menjalankannya**, siapa pun yang mengikat tombolnya.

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

## Tabel tombol

`keys` milik sebuah widget memetakan spesifikasi tombol ke perintah. Ketika sebuah tombol sampai ke widget yang berada di jalur fokus, tabelnya diperiksa lebih dulu sebelum `on_key`-nya. Tabel-tabel digabungkan menuruni hierarki kelas, dan binding milik subkelas yang menang.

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

- **Spesifikasi tombol** ditulis dengan huruf kecil, dengan pengubah berurutan `ctrl+alt+shift+super`; spasi ditulis `space`, `+` ditulis `plus`. Akord (chord) adalah beberapa tombol yang dipisahkan spasi: `"ctrl+k b"`. Spesifikasi yang tidak mungkin cocok dengan tombol apa pun ditolak saat kelasnya dibuat.
- **Perintah yang tidak ditangani siapa pun dinonaktifkan**, dan tombol milik perintah yang nonaktif diteruskan seolah-olah tidak terikat.
- **Handler terdekat yang memutuskan.** Timpa [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal) untuk menyebutkan alasan penolakan (butir menu atau butir bilah tombol yang berwarna kelabu menampilkannya sebagai tooltip); [`enables()`](../../reference/navkit/widget.md#widgetenables) sama dengan `not refusal(...)`.
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) mengembalikan `True`/`False` untuk sakelar, yang ditampilkan menu sebagai tanda centang; `None` untuk yang lain.
- Bacalah nilai-nilai ini dari state reaktif: menu dan bilah tombol menanyakannya pada setiap frame.

Dalam markup, tabel itu berupa blok `keys:` pada akar:

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## Tabel milik aplikasi

`Application.keys` diperiksa sebelum widget mana pun, untuk tombol yang harus berfungsi di mana saja, dan **menyingkir selama ada modal yang terbuka**. `on_key` milik aplikasi sendiri melihat tombol setelah tabel itu dan sebelum widget-widget.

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

## Menjalankan perintah dari kode

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) meminta sebuah perintah seolah-olah tombolnya ditekan; butir menu dan tombol pada bilah tombol memanggilnya. [`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) dan [`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) menjawab apa yang perlu ditampilkan oleh menu.

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## Bilah tombol

Bilah tombol Navigator dibaca dari binding: [`app.bindings()`](../../reference/navkit/app/input.md#inputbindings) adalah setiap tombol yang meminta perintah dari tempat keyboard berada saat ini, yang terdekat lebih dulu. [`key_label()`](../../reference/navkit/commands.md#key_label) menuliskan tombol untuk ditampilkan, dan [`key_for()`](../../reference/navkit/commands.md#key_for) mencari tombol yang menjalankan sebuah perintah.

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

Jadi bilah tombol menampilkan *F3 View* secara utuh dan *F4 Edit* berwarna kelabu. Tombol yang diterima widget tanpa tabel (Space pada daftar, panah pada suatu mode) ditawarkan ke bilah tombol oleh [`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) sebagai pasangan `(label, caption)`. Setiap petunjuk tombol tempatnya di bilah tombol, tidak pernah di bingkai jendela.
