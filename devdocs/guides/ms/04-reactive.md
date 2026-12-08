<!-- source: 6222934c4d1d -->
# Nilai reaktif

Atribut reaktif kelihatan seperti atribut biasa tetapi mengingati siapa yang membacanya. Ubah nilainya, dan
segala-galanya yang diterbitkan daripadanya menjadi lapuk; widget yang melukisnya akan melukis semula. Semuanya
terdapat dalam [`navkit.reactive`](../../reference/navkit/reactive.md).

| Pengisytiharan | Apakah ia |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | sumber: nilai yang anda berikan |
| [`computed`](../../reference/navkit/reactive.md#computed) | nilai yang diterbitkan daripada nilai lain, dikira semula apabila dibaca selepas nilai-nilai itu berubah |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | atribut reaktif bagi *satu tika* yang mengikut sesuatu ungkapan |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | kesan sampingan yang dijalankan semula selepas inputnya berubah |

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

Sebarang objek yang mempunyai `__dict__` boleh membawanya; pada [`Widget`](../../reference/navkit/widget.md#widget),
perubahan pada mana-mana atribut reaktif meminta lukisan semula. Berikan nilai lalai yang boleh diubah dengan
`factory=`: `entries: list = reactive(factory=list)`.

**Penulisan diperiksa berdasarkan anotasi.** `count: int = reactive(0)` menolak `str` dengan
[`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (sejenis `TypeError`). Anotasikan sebagai
`Any`, atau tidak langsung, untuk melangkau pemeriksaan itu.

## Koleksi mesti digantikan

Perubahan disedari apabila atribut itu diberikan nilai yang *berbeza*. Mengubah senarai di tempatnya dan memberikannya
semula tidak mengubah apa-apa.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## Nilai terkira tidak boleh menulis

Nilai terkira (computed) adalah tulen: ia boleh dijalankan semula pada bila-bila masa, malah di tengah-tengah
lukisan. Memberikan nilai kepada atribut reaktif daripadanya menimbulkan
[`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror). Gunakan kesan untuk itu.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## Ikatan

`obj.attr = bind(lambda obj: ...)` menjadikan atribut satu tika mengikut sesuatu ungkapan. Ungkapan itu menerima
objek yang memiliki atribut tersebut; ia berjalan secara malas dan berjalan semula hanya apabila sesuatu yang
dibacanya telah berubah. Inilah yang menjadi hasil kompilasi ungkapan sifat dalam penanda.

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

- **Memberikan nilai di atas ikatan yang masih hidup menimbulkan ralat.** `unbind()` dahulu, atau berikan `bind()`
  lain untuk menggantikannya.
- [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound)
  dan [`peek()`](../../reference/navkit/reactive.md#peek) menamakan atribut melalui atribut kelasnya
  (`Widget.width`), bukan melalui rentetan.
- `bind()` pada atribut yang tidak reaktif hanya disimpan: tiada apa-apa yang mengikutnya. Repr-nya,
  `<unassigned binding ...>`, mendedahkan perkara itu.
- Sifat widget yang dinavigasi oleh widget itu sendiri, seperti `path` sebuah panel, tidak boleh diikat: nilainya
  diberikan semasa pengguna bergerak. Berikan nilai permulaan sebaliknya.

## Kesan

Kesan berjalan sekali dengan serta-merta (begitulah cara ia mengetahui apa yang dibacanya), kemudian sekali lagi
selepas mana-mana nilai tersebut berubah. Ia berjalan **selepas kelompok peristiwa, sebelum lukisan**, tidak
sekali-kali di tengah-tengah pengendali. Ia boleh memberikan nilai, membaca cakera melalui thread, atau apa-apa
sahaja yang lain.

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

**Kesan tempatnya dalam `mounted()`** bagi mana-mana widget yang boleh dibuang dan diletakkan semula:
[`remove()`](../../reference/navkit/widget.md#widgetremove) melupuskan kesan seluruh subpepohon, dan widget yang
diletakkan semula akan dilekapkan sekali lagi. `effect()` memulangkan pemegang yang `dispose()`-nya menghentikan kesan
itu lebih awal.

Gunakan [`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek) untuk membaca nilai di dalam kesan tanpa
bergantung padanya, lazimnya atribut yang akan diberikan nilai oleh kesan itu.

## Menguji tanpa aplikasi

Tanpa gelung yang berjalan, tiada apa-apa yang menjalankan kesan yang beratur. Ujian yang mengubah model secara
langsung memanggil [`settle()`](../../reference/navigator/testing.md#settle) sebelum membuat penegasan.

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
