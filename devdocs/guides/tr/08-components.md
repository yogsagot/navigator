<!-- source: 2211cbe34092 -->
# Bileşenler

Bir bileşen, işaretlemeyle, Python'la ya da ikisiyle birden yazılmış tek bir widget sınıfıdır. Bu sayfa iki yarının
nasıl birbirine oturduğunu, dosyaların nereye konduğunu ve nasıl derlendiklerini anlatır.

## Dosyalar

`navml/widgets/dialog/label/` iki yarısı da olan bir bileşeni barındırır:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` birleştirilmiş sınıfı verir. İçe aktarma sırasında üretilmiş sınıf,
elle yazılmış sınıfın temel sınıfı olur; böylece `label.py`, işaretlemenin bildirdiği her özelliği ve alt öğeyi görür.

Bileşeni içe aktaran için üç biçim birbirinin yerine geçebilir:

| Biçim | Örnek | Ne zaman |
|---|---|---|
| yalnızca işaretleme | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | yalnızca bildirir ve alt öğeleri yerleştirir |
| yalnızca Python | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | işaretlemenin daha iyi söyleyeceği hiçbir şey bildirmez |
| ikisi birden | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | alt öğeleri vardır *ve* çizer ya da metotlara ihtiyaç duyar |

## İki yarı

İşaretleme yarısı:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

Elle yazılmış yarı, işaretlemeyle aynı sınıfı ve aynı temel sınıfı adlandırır, asla üretilmiş sınıfı değil:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- Elle yazılmış bir `__init__` önce `super().__init__(**kwargs)`'ı çağırır; `id`'si olan her alt öğe bundan sonra
  vardır.
- Bir bileşenin bildirilmiş özellikleri anahtar sözcüklü argümanlar olarak gelir: `Label(text="~N~ame", link=entry)`.
  Bilinmeyen bir anahtar sözcük istisna fırlatır.
- [`Component.built()`](../../reference/navml/component.md#componentbuilt), türetilmiş bir belgenin alt öğeleri dahil
  bütün ağaç var olduğunda bir kez çalışır. Her alt öğeye ihtiyaç duyan ama bir uygulama gerektirmeyen işler için onu
  geçersiz kılın.
- İşaretlemedeki ifadelerin okuduğu bir özellik yalnızca Python'da değil, işaretlemede de (`property`) bildirilmelidir.

## Dizinler ve `__init__.py`

Her bileşen modülünün adını taşıyan bir dizin alır ve dosyalar bu adı tekrarlar. Dizinin `__init__.py` dosyası sınıfı
yeniden dışa aktarır:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

Bir bileşen paketi kendini bir kez, kendi `__init__.py` dosyasında kaydeder; böylece işaretlemesi içe aktarma
sırasında bulunur:

```python
import navml

navml.register(__name__)
```

Bileşenler gruplanır (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`). Bir grubun
`__init__.py` dosyası bir docstring'den başka bir şey içermez: tek bir bileşeni içe aktarmak komşularını içe
aktarmamalıdır, çünkü bir belgeyi derlemek kullandığı bileşenleri içe aktarır.

## Derleme

Herhangi bir `.nml` dosyasını düzenledikten sonra yeniden üretin. İşaretleme barındıran her paketi adlandırın:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` hiçbir şey yazmaz ve üretilmiş bir dosya artık işaretlemesiyle uyuşmadığında 1 ile çıkar. `.pyi` taslağı
(stub) elle yazılmış yarının metotlarını ve içe aktarmalarını da kopyalar; bu yüzden bir bileşenin `.py` dosyasını
(ya da mixin'lerinden birini) düzenlemek de onu eskitebilir: bundan sonra da yeniden derleyin.

- Üretilmiş bir dosya `# navml: generated` ile başlar ve yalnızca öyle başlıyorsa üzerine yazılır.
- `*_nml.py` ya da `.pyi` dosyalarını asla elle düzenlemeyin; bir sonraki derleme onları değiştirir.
- Yalın `python -m navml build` yalnızca kurulu `navml` paketini derler.

Aynı derleme bir fonksiyondur: [`navml.build.build()`](../../reference/navml/build.md#build). Bu örnek, bir bileşeni
geçici bir pakette derler ve kullanır:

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

## Bir bileşenden türetmek

Bir belge başka bir bileşenden herhangi bir sınıf gibi türer. Kendi alt öğeleri temel sınıfınkilerden sonra
oluşturulur ve özellik satırları temel sınıfın bildirdiklerini ayarlar:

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

`modal_width: 52`, temel sınıfın geometrisini bağladığı bir özelliğe değer atar. Bunun yerine `width: 52` yazmak,
temel sınıfın bağlamasının üzerine değer atar ve istisna fırlatır.

## Yalnızca Python bileşenleri

İşaretlemesi olmayan bir bileşen, aynı `__init__.py` ile bir bileşen dizinindeki sıradan bir sınıftır. Anahtar
sözcüklü argümanları herhangi bir `Widget` gibi alır:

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

## Büyük bir sınıfı mixin'lere bölmek

Tek bir dosyaya sığmayacak kadar büyük, elle yazılmış bir yarı, özelliklere göre bileşen dizinindeki
[`Mixin`](../../reference/navkit/widget.md#mixin) modüllerine (karışım sınıfları) bölünür. Her biri yalnızca metotları
tutar; durum, `keys` ve `checks` sınıfta kalır.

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

- Temel sınıflar arasında önce mixin'ler gelir; işaretlemenin temel sınıfı en sonda gelir.
- Bir mixin `keys`, `checks`, `enables` ya da herhangi bir `reactive`/`computed` bildiremez; bu içe aktarma sırasında
  reddedilir.
- Her `on_*` metodu, her yerde olduğu gibi bir mixin'de de `async def`'tir.
- Birkaç mixin'in paylaştığı yardımcılar, sınıfın `.py` dosyasına değil, kardeş bir modüle (`helpers.py`) konur;
  aksi bir içe aktarma döngüsü olurdu.
- Bölünmüş, yalnızca Python'dan oluşan bir sınıf (`.nml` yok), mixin'lerinin `TYPE_CHECKING` altında `_Base` olarak
  içe aktardığı, üretilmiş bir `<stem>_surface.pyi` alır; bunu `navml build` yazar.
