<!-- source: 5d5c54aadec6 -->
# Widget dari Python

Segala yang dilakukan oleh penanda boleh dilakukan dalam Python: penanda hanya menjana Python. Halaman ini membina, mengubah, mengikat, mencari, memberi fokus kepada dan mengalih keluar widget dalam kod, dan menutup dengan peraturan yang sering memerangkap.

## Membina

Setiap [`Widget`](../../reference/navkit/widget.md#widget) mengambil geometrinya dan `parent` sebagai argumen kata kunci. Sebuah komponen juga mengambil setiap sifat yang diisytiharkannya:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

Setiap anak yang dibina oleh penanda sesebuah komponen sudah wujud selepas pembina: `dialog.ok`, `dialog.cancel`, `host.entry`.

## Menambah dan meletakkan

`parent.add(child)` (atau `parent=` dalam pembina) memasang sebuah widget. Jika ditambah pada widget yang sudah berada di skrin, ia terus disusun atur dan dilekapkan (mounted).

Induk `Widget` biasa menyusun atur anak-anaknya ke dalam saiznya sendiri kecuali jika sesuatu sisi **diikat**. Untuk meletakkan anak sendiri, ikatlah ia:

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
status = Widget(parent=root)
status.pin_rect(0, 23, 80, 1)                 # this rectangle, kept
backdrop = Widget(parent=root)
backdrop.fill_parent()                        # the parent's whole area, following it
sidebar = Widget(parent=root)
sidebar.pin_edges(left=0, top=1, bottom=1)    # insets, as markup's anchors:
sidebar.width = 20
```

Anak sebuah komponen penanda (sebuah `Dialog`, sebuah `Window`) mengekalkan apa yang diberikan kepadanya: komponen tidak pernah menyusun atur anak-anaknya.

## Widget anda sendiri, dijalankan tanpa skrin

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.screen import Surface
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Counter(Widget):
    count: int = reactive(0)

    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        self.can_focus = True

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, f"Count: {self.count}", self.style, self.width)

    async def on_key(self, event: KeyEvent) -> bool:
        if event.key == "+":
            self.count += 1          # a reactive write: the widget repaints
            return True
        return False                 # not ours: let it go on


root = Widget()
counter = Counter(parent=root)
counter.pin_rect(2, 1, 20, 1)
terminal = FakeTerminal(40, 5)
app = Application(root, terminal=terminal)

run_app(app, [
    lambda app: counter.focus(),
    KeyEvent(key="+", char="+"),
    KeyEvent(key="+", char="+"),
])
assert counter.count == 2
assert "Count: 0" in terminal.frames[0]
```

- Setiap pengendali `on_*` ialah `async def`; pengendali segerak ditolak semasa kelas dibuat.
- Pengendali mengembalikan True apabila ia telah menggunakan peristiwa itu.
- Atribut reaktif yang ditulis di mana-mana melukis semula apa sahaja yang membacanya.

## Mengubah sifat

Berikan nilai kepada atribut reaktif dan semua yang membacanya akan mengikut. Dua perkara ditolak atau terlepas:

- **Memberikan nilai di atas ikatan yang hidup menimbulkan ralat.** `unbind()` dahulu.
- **Koleksi mesti diganti, bukan diubah**, untuk dikira sebagai berubah: `w.items = [*w.items, "new"]`, jangan sekali-kali `w.items.append("new")`.

<!-- test -->
```python
from navkit.reactive import ReactiveError, bind, is_bound, unbind
from navkit.widget import Widget

root = Widget(width=80, height=24)
side = Widget(parent=root)
side.width = bind(lambda w: w.parent.width // 2)     # what markup's `width: parent.width // 2` is
assert side.width == 40
root.width = 100
assert side.width == 50

try:
    side.width = 10
except ReactiveError:
    pass                                             # bound: refused
else:
    raise AssertionError("assigning over a binding should raise")

unbind(side, Widget.width)                           # keep 50, follow nothing
side.width = 10
assert side.width == 10 and not is_bound(side, Widget.width)
```

`unbind()` menamakan atribut mengikut pengisytiharannya (`Widget.width`, `Label.text`), bukan dengan rentetan.

Ikatan **mengalah** (yielding) ialah nilai lalai yang diganti oleh pemberian nilai biasa dan bukannya ditolak. Kapsyen terjemahan penanda diikat dengan cara itu, sebab itulah `dialog.ok.text = "~S~ave"` berfungsi di atas `text: "O~K~"`:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

Rupa sebuah widget ditulis dengan `inline_style` atau `merge_style()`; `style`nya ialah nilai terkira (computed) dan tidak boleh diberikan nilai.

## Kesan diletakkan dalam `mounted()`

Sebuah [`effect`](../../reference/navkit/reactive.md#effect) menjalankan fungsi sekarang dan sekali lagi setiap kali apa yang dibacanya berubah. Mengalih keluar widget melupuskan kesannya, jadi widget yang boleh dialih keluar dan dipasang semula (setiap kotak dialog, setiap tetingkap) mengisytiharkannya dalam [`mounted()`](../../reference/navkit/widget.md#widgetmounted), yang dijalankan pada setiap pemasangan. Lepaskan apa sahaja di luar graf reaktif (pemasa, proses) dalam [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting).

<!-- test -->
```python
from navkit.application import Application
from navkit.reactive import effect, reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, settle


class Watcher(Widget):
    ticks: int = reactive(0)

    def mounted(self) -> None:
        super().mounted()
        self.seen = []
        effect(self, lambda w: w.seen.append(w.ticks))


root = Widget()
app = Application(root, terminal=FakeTerminal(40, 5))
watcher = Watcher(parent=root)        # mounted: the effect runs once
watcher.ticks = 1
settle()                              # what the loop does between events
assert watcher.seen == [0, 1]

root.remove(watcher)                  # its effects are disposed
watcher.ticks = 2
settle()
assert watcher.seen == [0, 1] and not watcher.is_mounted
```

Di luar gelung yang berjalan, panggil `settle()` daripada `navigator.testing` antara sesuatu perubahan dan membaca apa yang dilakukan oleh kesan.

## Mencari widget

Tiada bahasa pertanyaan; pepohon terdiri daripada atribut biasa.

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| Untuk mencapai | Gunakan |
|---|---|
| anak penanda | `id`nya sebagai atribut: `dialog.ok`, `field.entry` |
| pepohon | `widget.children`, `widget.parent` |
| aplikasi | `widget.application` (None sehingga dipasang) |
| apa yang memegang papan kekunci | `app.focused` |
| kotak dialog atau menu teratas | `app.modal` |
| tetingkap | `desktop.windows()`, `desktop.active_window` |
| kawalan kotak dialog | `dialog.controls()` |

`Widget.name` ialah apa yang dipadankan oleh pemilih `#name` dalam helaian gaya; ia bukan id.

## Fokus

[`focus()`](../../reference/navkit/widget.md#widgetfocus) memberikan papan kekunci kepada sebuah widget dan menjawab sama ada ia berjaya: widget itu mesti mempunyai `can_focus`, kelihatan, tidak dinyahdayakan, dipasang, dan berada di dalam kotak dialog teratas jika ada. `app.focus_next()` dan `app.focus_next(reverse=True)` ialah Tab dan Shift+Tab.

**Pindahkan fokus dalam panggilan yang sama yang mengubah apa yang ditunjukkan**, jangan sekali-kali dari kesan, yang hanya dijalankan selepas seluruh kelompok peristiwa:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

Kotak dialog atau tetingkap menyatakan kawalan mana yang mula-mula menerima papan kekunci dengan `first_focus`, dalam penanda atau sebagai argumen kata kunci.

## Mengalih keluar

`parent.remove(child)` menyahlekap anak itu dan semua yang berada di bawahnya, menjalankan `unmounting()` mereka, melupuskan kesan mereka dan menggugurkan fokus jika fokus berada di dalamnya. Widget itu boleh ditambah semula kemudian.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## Menutup tetingkap dan kotak dialog

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

Jangan sekali-kali mengalih keluar kotak dialog atau tetingkap daripada induknya dengan tangan: `close()` juga menjawab sesiapa yang sedang menunggunya dan mengaktifkan tetingkap seterusnya.

## Memulakan kotak dialog dari pengendali

Pengendali yang menunggu (await) kotak dialog membekukan program: ia memegang gelung yang sepatutnya melukis kotak dialog itu dan menghantar kekuncinya. Mulakan kerja itu dengan `spawn` dan kembali:

```python
from navkit.events import KeyEvent
from navkit.widget import Widget
from navml.widgets import Dialog


class Panel(Widget):
    async def on_key(self, event: KeyEvent) -> bool:
        if event.key == "f8":
            self.spawn(self.erase())    # started; the handler returns at once
            return True
        return False

    async def erase(self) -> None:
        answer = await Dialog(title="Erase", prompt="Erase it?", buttons="yes-no").execute(self.application)
        if answer is True:
            ...
```

`spawn` memerlukan aplikasi yang sedang berjalan; ia menimbulkan ralat pada widget yang tidak dipasang pada aplikasi.
