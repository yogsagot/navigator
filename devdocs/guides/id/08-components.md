<!-- source: 2211cbe34092 -->
# Komponen

Komponen adalah satu kelas widget, yang ditulis dalam markup, dalam Python, atau dalam keduanya. Halaman ini membahas bagaimana kedua bagiannya saling melengkapi, di mana berkas-berkasnya diletakkan, dan cara mem-build-nya.

## Berkas-berkasnya

`navml/widgets/dialog/label/` memuat sebuah komponen dengan kedua bagiannya:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` memberikan kelas hasil penggabungan. Saat diimpor, kelas yang dibangkitkan menjadi kelas dasar bagi kelas yang ditulis tangan, sehingga `label.py` melihat setiap properti dan anak yang dideklarasikan markup.

Ketiga bentuk ini dapat saling dipertukarkan bagi siapa pun yang mengimpor komponennya:

| Bentuk | Contoh | Kapan |
|---|---|---|
| markup saja | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | komponen hanya mendeklarasikan dan menempatkan anak |
| Python saja | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | komponen tidak mendeklarasikan apa pun yang lebih baik dinyatakan markup |
| keduanya | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | komponen memiliki anak *dan* menggambar, atau memerlukan metode |

## Dua bagian

Bagian markup:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

Bagian yang ditulis tangan menyebut kelas yang sama dan kelas dasar yang sama dengan markup, tidak pernah kelas yang dibangkitkan:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- `__init__` yang ditulis tangan memanggil `super().__init__(**kwargs)` lebih dulu; setelah itu setiap anak yang memiliki `id` sudah ada.
- Properti yang dideklarasikan sebuah komponen datang sebagai argumen kata kunci: `Label(text="~N~ame", link=entry)`. Kata kunci yang tidak dikenal memunculkan eksepsi.
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) dijalankan setelah seluruh pohon, termasuk anak-anak dokumen turunan, sudah ada. Timpa metode ini untuk pekerjaan yang memerlukan setiap anak tetapi tidak memerlukan aplikasi.
- Properti yang dibaca oleh ekspresi di markup harus dideklarasikan di markup (`property`), tidak hanya di Python.

## Direktori dan `__init__.py`

Setiap komponen mendapat direktori yang dinamai menurut modulnya, dan berkas-berkasnya mengulang nama itu. `__init__.py` milik direktori itu mengekspor ulang kelasnya:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

Sebuah paket komponen mendaftarkan dirinya sekali, di `__init__.py` miliknya sendiri, agar markup-nya ditemukan saat diimpor:

```python
import navml

navml.register(__name__)
```

Komponen dikelompokkan (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`). `__init__.py` milik sebuah kelompok hanya berisi docstring: mengimpor satu komponen tidak boleh ikut mengimpor tetangga-tetangganya, karena mem-build sebuah dokumen mengimpor komponen-komponen yang dipakainya.

## Build

Setelah mengubah `.nml` apa pun, bangkitkan ulang. Sebutkan setiap paket yang memuat markup:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` tidak menulis apa pun dan keluar dengan status 1 bila sebuah berkas yang dibangkitkan tidak lagi cocok dengan markup-nya. Stub `.pyi` juga menyalin metode dan impor dari bagian yang ditulis tangan, sehingga mengubah `.py` sebuah komponen (atau salah satu mixin-nya) juga dapat membuatnya usang: lakukan build ulang setelah itu juga.

- Berkas yang dibangkitkan diawali `# navml: generated` dan hanya ditimpa bila memang diawali baris itu.
- Jangan pernah mengubah `*_nml.py` atau `.pyi` dengan tangan; build berikutnya akan menggantinya.
- `python -m navml build` tanpa argumen hanya mem-build paket `navml` yang terpasang.

Build yang sama tersedia sebagai fungsi, [`navml.build.build()`](../../reference/navml/build.md#build). Contoh ini mem-build sebuah komponen di dalam paket sekali pakai lalu menggunakannya:

<!-- test -->
```python
import importlib
import sys
import textwrap
from pathlib import Path

from navml.build import build

package = Path("greeting")
component = package / "greeter"
component.mkdir(parents=True)
(package / "__init__.py").write_text("import navml\nnavml.register(__name__)\n")
(component / "__init__.py").write_text("from greeting.greeter.greeter import Greeter\n")
(component / "greeter.nml").write_text(textwrap.dedent("""\
    from navml.widgets.dialog.static_text import StaticText

    Greeter:
        property who: "world"

        StaticText:
            id: line
            width: parent.width
            text: "Hello, " + root.who
"""))
(component / "greeter.py").write_text(textwrap.dedent("""\
    from navkit.widget import Widget


    class Greeter(Widget):
        def shout(self) -> str:
            return self.line.text.upper()
"""))

report = build([package])
assert sorted(p.name for p in report.written) == ["greeter.pyi", "greeter_nml.py"]

sys.path.insert(0, ".")
try:
    from greeting.greeter import Greeter

    greeter = Greeter(who="Ada", width=20)
    assert greeter.line.text == "Hello, Ada"
    greeter.who = "Grace"
    assert greeter.shout() == "HELLO, GRACE"
finally:
    sys.path.remove(".")
    for name in [m for m in sys.modules if m.startswith("greeting")]:
        del sys.modules[name]
    importlib.invalidate_caches()
```

## Menurunkan dari sebuah komponen

Sebuah dokumen diturunkan dari komponen lain seperti kelas mana pun. Anak-anaknya sendiri dibangun setelah anak-anak milik kelas dasar, dan baris-baris propertinya mengisi apa yang dideklarasikan kelas dasar:

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: F7: make a directory.
MkdirDialog(Dialog):
    modal_width: 52
    modal_height: 8
    title: "Make directory"

    Field:
        id: entry
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~D~irectory name"
        label_width: 21
        history_id: "mkdir"
```

```python
# mkdir_dialog.py
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class MkdirDialog(Dialog):
    def accept(self) -> Any:
        return self.entry.value.strip() or None
```

`modal_width: 52` menugaskan properti yang menjadi sumber binding geometri milik kelas dasar. Menulis `width: 52` sebagai gantinya akan menugaskan nilai di atas binding milik kelas dasar dan memunculkan eksepsi.

## Komponen Python saja

Komponen tanpa markup adalah kelas biasa di dalam direktori komponen, dengan `__init__.py` yang sama. Komponen ini menerima argumen kata kunci seperti `Widget` mana pun:

```python
from navkit.reactive import reactive
from navkit.screen import Surface
from navkit.widget import Widget


class Meter(Widget):
    """A bar as wide as *value* out of *total*."""

    value: int = reactive(0)
    total: int = reactive(100)

    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        self.height = 1

    def render(self, surface: Surface) -> None:
        filled = self.width * self.value // max(1, self.total)
        surface.draw_text(0, 0, "#" * filled, self.style, self.width)
```

## Memecah kelas besar menjadi mixin

Bagian yang ditulis tangan yang terlalu besar untuk satu berkas dipecah menurut fitur menjadi modul-modul [`Mixin`](../../reference/navkit/widget.md#mixin) di direktori komponen. Masing-masing hanya memuat metode; state, `keys` dan `checks` tetap di kelasnya.

```text
manager/manager/
    manager.nml
    manager.py         class Manager(Copying, Views, Window)
    copying.py         class Copying(_Base)
    views.py           class Views(_Base)
```

```python
# copying.py
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from navigator.widgets.manager.manager import Manager as _Base
else:
    from navkit.widget import Mixin as _Base


class Copying(_Base):
    async def on_copy(self, event) -> bool:
        self.spawn(self.copy_files())
        return True

    async def copy_files(self) -> None:
        ...
```

```python
# manager.py
from navml.widgets.window import Window

from navigator.widgets.manager.manager.copying import Copying
from navigator.widgets.manager.manager.views import Views


class Manager(Copying, Views, Window):
    ...
```

- Mixin ditulis lebih dulu di antara kelas-kelas dasar; kelas dasar dari markup ditulis terakhir.
- Mixin tidak boleh mendeklarasikan `keys`, `checks`, `enables` atau `reactive`/`computed` apa pun; hal itu ditolak saat impor.
- Setiap metode `on_*` adalah `async def`, di mixin seperti di tempat lain.
- Fungsi bantu yang dipakai bersama beberapa mixin diletakkan di modul saudara (`helpers.py`), bukan di `.py` milik kelas itu, yang akan menimbulkan impor melingkar.
- Kelas Python saja yang dipecah (tanpa `.nml`) mendapat `<stem>_surface.pyi` yang dibangkitkan, yang diimpor mixin-mixinnya sebagai `_Base` di bawah `TYPE_CHECKING`; `navml build` yang menulisnya.
