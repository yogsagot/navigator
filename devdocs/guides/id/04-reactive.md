<!-- source: 6222934c4d1d -->
# Nilai reaktif

Atribut reaktif tampak seperti atribut biasa, tetapi ia mengingat siapa yang membacanya. Ubahlah, maka semua yang
diturunkan darinya menjadi usang; widget yang menggambarnya akan menggambar ulang. Semuanya berada di
[`navkit.reactive`](../../reference/navkit/reactive.md).

| Deklarasi | Apa itu |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | sumber: nilai yang Anda tetapkan |
| [`computed`](../../reference/navkit/reactive.md#computed) | nilai yang diturunkan dari nilai lain, dihitung ulang ketika dibaca setelah nilai-nilai itu berubah |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | atribut reaktif milik *satu instans* yang mengikuti sebuah ekspresi |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | efek samping yang dijalankan ulang setelah masukannya berubah |

## `reactive` dan `computed`

<!-- test -->
```python
from navkit.reactive import computed, reactive


class Selection:
    names: tuple[str, ...] = reactive(())
    cursor: int = reactive(0)

    @computed
    def current(self) -> str | None:
        return self.names[self.cursor] if self.names else None


selection = Selection()
selection.names = ("a.txt", "b.txt")
selection.cursor = 1
assert selection.current == "b.txt"  # recomputed on read, once
```

Objek apa pun yang memiliki `__dict__` dapat membawanya; pada sebuah
[`Widget`](../../reference/navkit/widget.md#widget), perubahan pada atribut reaktif mana pun meminta penggambaran
ulang. Berikan nilai bawaan yang dapat diubah (mutable) dengan `factory=`: `entries: list = reactive(factory=list)`.

**Setiap penulisan diperiksa terhadap anotasinya.** `count: int = reactive(0)` menolak `str` dengan
[`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (sebuah `TypeError`). Beri anotasi `Any`,
atau jangan beri anotasi sama sekali, untuk melewati pemeriksaan itu.

## Koleksi harus diganti

Perubahan baru diketahui ketika atribut itu diberi nilai yang *berbeda*. Mengubah list di tempat lalu menetapkannya
kembali tidak mengubah apa pun.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## Nilai terhitung tidak boleh menulis

Nilai terhitung (computed) bersifat murni: ia dapat dijalankan ulang kapan saja, bahkan di tengah penggambaran.
Menetapkan atribut reaktif dari dalamnya memunculkan
[`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror). Gunakan efek untuk itu.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## Binding

`obj.attr = bind(lambda obj: ...)` membuat atribut satu instans mengikuti sebuah ekspresi. Ekspresi itu menerima objek
pemilik atribut; ia dijalankan secara malas (lazy) dan hanya dijalankan ulang ketika sesuatu yang dibacanya telah
berubah. Inilah hasil kompilasi ekspresi properti dalam markup.

<!-- test -->
```python
from navkit.reactive import ReactiveError, bind, is_bound, reactive, unbind
from navkit.widget import Widget

parent = Widget(width=80, height=25)
child = parent.add(Widget())
child.width = bind(lambda w: w.parent.width // 2)
assert child.width == 40
parent.width = 100
assert child.width == 50

try:
    child.width = 10  # assigning over a live binding raises
except ReactiveError:
    pass

unbind(child, Widget.width)  # keeps the last value; now assignable again
child.width = 10
assert not is_bound(child, Widget.width)
```

- **Menetapkan nilai di atas binding yang masih aktif memunculkan eksepsi.** Panggil `unbind()` lebih dulu, atau
  tetapkan `bind()` lain untuk menggantinya.
- [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound)
  dan [`peek()`](../../reference/navkit/reactive.md#peek) menyebut atribut melalui atribut kelasnya (`Widget.width`),
  bukan melalui string.
- `bind()` pada atribut yang tidak reaktif hanya disimpan begitu saja: tidak ada yang mengikutinya. Repr-nya,
  `<unassigned binding ...>`, menunjukkan hal itu.
- Properti widget yang dinavigasi oleh widget itu sendiri, seperti `path` sebuah panel, tidak dapat diikat: nilainya
  ditetapkan seiring pengguna berpindah. Berikan nilai awal sebagai gantinya.

## Efek

Efek (effect) dijalankan sekali saat itu juga (begitulah ia mengetahui apa yang dibacanya), lalu sekali lagi setelah
salah satu nilai itu berubah. Ia berjalan **setelah batch peristiwa, sebelum penggambaran**, tidak pernah di tengah
sebuah handler. Ia boleh menetapkan nilai, membaca disk melalui thread, atau apa pun lainnya.

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import effect, reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Viewer(Widget):
    path: str = reactive("")
    title: str = reactive("")

    def mounted(self):
        # In mounted(), not __init__: remove() disposes a widget's effects.
        effect(self, Viewer._retitle)

    def _retitle(self):
        self.title = f"View: {self.path or 'nothing'}"

    async def on_key(self, event):
        self.path = "/etc/hosts"
        return True


viewer = Viewer()
run_app(Application(viewer, terminal=FakeTerminal()), [KeyEvent("enter")])
assert viewer.title == "View: /etc/hosts"
```

**Efek berada di `mounted()`** untuk widget mana pun yang dapat dilepas lalu dipasang kembali:
[`remove()`](../../reference/navkit/widget.md#widgetremove) membuang efek seluruh subpohon, dan widget yang dipasang
kembali di-mount lagi. `effect()` mengembalikan sebuah handle yang `dispose()`-nya menghentikan efek itu lebih awal.

Gunakan [`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek) untuk membaca nilai di dalam efek tanpa
bergantung padanya, biasanya atribut yang akan ditetapkan oleh efek itu.

## Pengujian tanpa aplikasi

Jika tidak ada loop yang berjalan, tidak ada yang menjalankan efek yang sedang antre. Tes yang mengubah model secara
langsung memanggil [`settle()`](../../reference/navigator/testing.md#settle) sebelum memeriksa dengan assert.

<!-- test -->
```python
from navkit.reactive import effect, reactive
from navigator.testing import settle


class Model:
    query: str = reactive("")


model = Model()
searches = []
effect(model, lambda m: searches.append(m.query))
model.query = "*.py"
assert searches == [""]  # queued, not run
settle()
assert searches == ["", "*.py"]
```
