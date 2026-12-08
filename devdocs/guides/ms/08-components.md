<!-- source: 2211cbe34092 -->
# Komponen

Komponen ialah satu kelas widget, yang ditulis dalam penanda, dalam Python, atau dalam kedua-duanya. Halaman ini
menerangkan cara kedua-dua separuh itu bergabung, tempat fail-failnya diletakkan dan cara membinanya.

## Fail-failnya

`navml/widgets/dialog/label/` mengandungi komponen dengan kedua-dua separuh:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` memberikan kelas yang telah digabungkan. Semasa import, kelas yang
dijana menjadi kelas asas bagi kelas tulisan tangan, jadi `label.py` melihat setiap sifat dan anak yang diisytiharkan
oleh penanda.

Ketiga-tiga bentuk ini boleh ditukar ganti bagi sesiapa yang mengimport komponen itu:

| Bentuk | Contoh | Bila |
|---|---|---|
| penanda sahaja | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | ia hanya mengisytiharkan dan meletakkan anak |
| Python sahaja | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | ia tidak mengisytiharkan apa-apa yang lebih baik dinyatakan oleh penanda |
| kedua-duanya | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | ia mempunyai anak *dan* melukis, atau memerlukan kaedah |

## Kedua-dua separuh

Separuh penanda:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

Separuh tulisan tangan menamakan kelas yang sama dan kelas asas yang sama seperti penanda, tidak sekali-kali kelas
yang dijana:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- `__init__` tulisan tangan memanggil `super().__init__(**kwargs)` dahulu; setiap anak yang mempunyai `id` wujud
  selepas itu.
- Sifat yang diisytiharkan oleh komponen tiba sebagai argumen kata kunci: `Label(text="~N~ame", link=entry)`. Kata
  kunci yang tidak dikenali menimbulkan ralat.
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) dijalankan sebaik sahaja seluruh pokok
  wujud, termasuk anak dokumen terbitan. Tindihnya untuk kerja yang memerlukan setiap anak tetapi tidak memerlukan
  aplikasi.
- Sifat yang dibaca oleh ungkapan penanda mesti diisytiharkan dalam penanda (`property`), bukan dalam Python sahaja.

## Direktori dan `__init__.py`

Setiap komponen mendapat direktori yang dinamakan sempena modulnya, dan fail-failnya mengulangi nama itu. Fail
`__init__.py` direktori itu mengeksport semula kelasnya:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

Pakej komponen mendaftarkan dirinya sekali, dalam `__init__.py`nya sendiri, supaya penandanya ditemui semasa import:

```python
import navml

navml.register(__name__)
```

Komponen dikumpulkan (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`). Fail
`__init__.py` sesuatu kumpulan mengandungi docstring dan tiada apa-apa lagi: mengimport satu komponen tidak boleh
mengimport jirannya, kerana membina sesebuah dokumen mengimport komponen yang digunakannya.

## Membina

Selepas menyunting mana-mana `.nml`, jana semula. Namakan setiap pakej yang mengandungi penanda:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` tidak menulis apa-apa dan keluar dengan 1 apabila fail yang dijana tidak lagi sepadan dengan penandanya.
Stub `.pyi` juga menyalin kaedah dan import separuh tulisan tangan, jadi menyunting `.py` sesebuah komponen (atau salah
satu mixinnya) juga boleh menjadikannya lapuk: bina semula selepas itu juga.

- Fail yang dijana bermula dengan `# navml: generated` dan hanya ditulis ganti jika ia bermula begitu.
- Jangan sekali-kali menyunting `*_nml.py` atau `.pyi` secara manual; binaan seterusnya menggantikannya.
- `python -m navml build` tanpa argumen hanya membina pakej `navml` yang dipasang.

Binaan yang sama juga ialah fungsi, [`navml.build.build()`](../../reference/navml/build.md#build). Contoh ini membina
komponen dalam pakej sementara dan menggunakannya:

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

## Menerbitkan daripada komponen

Dokumen diterbitkan daripada komponen lain seperti mana-mana kelas. Anak-anaknya sendiri dibina selepas anak kelas
asas, dan baris sifatnya menetapkan apa yang diisytiharkan oleh kelas asas:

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

`modal_width: 52` mengumpukkan sifat yang digunakan oleh kelas asas untuk mengikat geometrinya. Menulis `width: 52`
sebaliknya akan mengumpukkan nilai ke atas ikatan kelas asas dan menimbulkan ralat.

## Komponen Python sahaja

Komponen tanpa penanda ialah kelas biasa dalam direktori komponen, dengan `__init__.py` yang sama. Ia menerima argumen
kata kunci sama seperti mana-mana `Widget`:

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

## Memecahkan kelas besar kepada mixin

Separuh tulisan tangan yang terlalu besar untuk satu fail dipecahkan mengikut ciri kepada modul
[`Mixin`](../../reference/navkit/widget.md#mixin) dalam direktori komponen. Setiap satu hanya mengandungi kaedah;
keadaan, `keys` dan `checks` kekal dalam kelas.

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

- Mixin didahulukan dalam senarai kelas asas; kelas asas penanda diletakkan terakhir.
- Mixin tidak boleh mengisytiharkan `keys`, `checks`, `enables` atau sebarang `reactive`/`computed`; itu ditolak
  semasa import.
- Setiap kaedah `on_*` ialah `async def`, dalam mixin seperti di mana-mana sahaja.
- Fungsi pembantu yang dikongsi oleh beberapa mixin diletakkan dalam modul adik-beradik (`helpers.py`), bukan dalam
  `.py` kelas itu, yang akan menyebabkan kitaran import.
- Kelas Python sahaja yang dipecahkan (tanpa `.nml`) mendapat `<stem>_surface.pyi` yang dijana, yang diimport oleh
  mixinnya sebagai `_Base` di bawah `TYPE_CHECKING`; `navml build` menulisnya.
