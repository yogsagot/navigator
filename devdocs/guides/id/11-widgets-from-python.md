<!-- source: 5d5c54aadec6 -->
# Widget dari Python

Semua yang dilakukan markup dapat dilakukan dengan Python: markup hanya membangkitkan kode Python. Halaman ini
membangun, mengubah, mengikat, mencari, memberi fokus, dan melepas widget di dalam kode, dan menutup dengan aturan
yang sering menjebak.

## Membuat widget

Setiap [`Widget`](../../reference/navkit/widget.md#widget) menerima geometrinya dan `parent` sebagai argumen kata
kunci. Sebuah komponen juga menerima setiap properti yang dideklarasikannya:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

Setiap anak yang dibangun oleh markup sebuah komponen sudah ada setelah konstruktor selesai: `dialog.ok`,
`dialog.cancel`, `host.entry`.

## Menambahkan dan menempatkan

`parent.add(child)` (atau `parent=` di konstruktor) memasang sebuah widget. Jika ditambahkan ke widget yang sudah
tampil di layar, widget itu langsung ditata dan dipasang (mount).

`Widget` biasa sebagai induk menata anak-anaknya ke dalam ukurannya sendiri, kecuali jika salah satu sisi anak
**diikat** (bound). Untuk menempatkan anak sendiri, ikatlah:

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

Anak-anak komponen markup (sebuah `Dialog`, sebuah `Window`) mempertahankan apa yang diberikan kepadanya: komponen
tidak pernah menata anak-anaknya.

## Widget buatan sendiri, dijalankan headless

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

- Setiap handler `on_*` adalah `async def`; handler sinkron ditolak saat kelasnya dibuat.
- Handler mengembalikan True jika telah menangani peristiwa itu.
- Atribut reaktif yang ditulis di mana pun menggambar ulang apa pun yang membacanya.

## Mengubah properti

Tetapkan atribut reaktif, dan semua yang membacanya akan mengikutinya. Ada dua hal yang ditolak atau terlewat:

- **Menetapkan nilai di atas binding yang aktif memunculkan eksepsi.** Lepaskan dulu dengan `unbind()`.
- **Koleksi harus diganti, bukan diubah isinya**, agar dianggap berubah: `w.items = [*w.items, "new"]`, jangan
  pernah `w.items.append("new")`.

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

`unbind()` menyebut atribut menurut deklarasinya (`Widget.width`, `Label.text`), bukan dengan string.

Binding **yielding** adalah nilai bawaan yang diganti oleh penetapan biasa alih-alih ditolak. Keterangan terjemahan
dalam markup diikat dengan cara itu, dan itulah sebabnya `dialog.ok.text = "~S~ave"` berhasil di atas
`text: "O~K~"`:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

Tampilan sebuah widget ditulis dengan `inline_style` atau `merge_style()`; `style`-nya adalah nilai terhitung
(computed) dan tidak dapat ditetapkan.

## Efek ditempatkan di `mounted()`

Sebuah [`effect`](../../reference/navkit/reactive.md#effect) menjalankan sebuah fungsi sekarang, lalu sekali lagi
setiap kali apa yang dibacanya berubah. Melepas sebuah widget membuang efek-efeknya, jadi widget yang dapat dilepas
lalu dipasang kembali (setiap kotak dialog, setiap jendela) mendeklarasikannya di
[`mounted()`](../../reference/navkit/widget.md#widgetmounted), yang berjalan setiap kali widget dipasang. Lepaskan apa
pun yang berada di luar graf reaktif (timer, proses) di
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting).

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

Di luar event loop yang berjalan, panggil `settle()` dari `navigator.testing` di antara sebuah perubahan dan
pembacaan hasil kerja efek.

## Mencari widget

Tidak ada bahasa kueri; pohonnya berupa atribut biasa.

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
| anak dari markup | `id`-nya sebagai atribut: `dialog.ok`, `field.entry` |
| pohon | `widget.children`, `widget.parent` |
| aplikasi | `widget.application` (None sampai dipasang) |
| apa yang memegang keyboard | `app.focused` |
| kotak dialog atau menu paling atas | `app.modal` |
| jendela-jendela | `desktop.windows()`, `desktop.active_window` |
| kontrol sebuah kotak dialog | `dialog.controls()` |

`Widget.name` adalah apa yang dicocokkan oleh selektor `#name` dalam stylesheet; itu bukan id.

## Fokus

[`focus()`](../../reference/navkit/widget.md#widgetfocus) memberikan keyboard kepada sebuah widget dan menjawab
apakah hal itu berhasil: widget harus memiliki `can_focus`, terlihat, tidak dinonaktifkan, terpasang, dan berada di
dalam kotak dialog paling atas jika ada.
`app.focus_next()` dan `app.focus_next(reverse=True)` adalah Tab dan Shift+Tab.

**Pindahkan fokus di dalam panggilan yang sama yang mengubah apa yang ditampilkan**, jangan pernah dari sebuah efek,
yang baru berjalan setelah seluruh batch peristiwa:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

Kotak dialog atau jendela menyatakan kontrol mana yang pertama kali menerima keyboard dengan `first_focus`, dalam
markup atau sebagai argumen kata kunci.

## Melepas widget

`parent.remove(child)` melepas (unmount) anak itu beserta semua yang ada di bawahnya, menjalankan `unmounting()`
mereka, membuang efek-efek mereka, dan menghilangkan fokus jika fokus berada di dalamnya. Widget itu dapat
ditambahkan lagi nanti.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## Menutup jendela dan kotak dialog

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

Jangan pernah melepas kotak dialog atau jendela dari induknya secara manual: `close()` juga menjawab siapa pun yang
meng-await-nya dan mengaktifkan jendela berikutnya.

## Memulai kotak dialog dari handler

Handler yang meng-await sebuah kotak dialog membekukan program: handler itu memegang event loop yang seharusnya
menggambar kotak dialog dan mengantarkan tombol-tombolnya. Mulailah pekerjaan itu dengan `spawn` lalu kembali:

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

`spawn` memerlukan aplikasi yang sedang berjalan; fungsi ini memunculkan eksepsi pada widget yang belum terpasang ke
aplikasi.
