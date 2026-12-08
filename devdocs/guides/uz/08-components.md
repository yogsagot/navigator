<!-- source: 2211cbe34092 -->
# Komponentlar

Komponent -- belgilash tilida, Python da yoki ikkalasida yozilgan bitta vidjet sinfi. Bu sahifada yarmlar bir-biriga
qanday mos tushishi, fayllar qayerga joylashishi va ularni qanday yigʻish haqida soʻz boradi.

## Fayllar

`navml/widgets/dialog/label/` ikkala yarmi bor komponentni saqlaydi:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` birlashtirilgan sinfni beradi. Import paytida generatsiya qilingan
sinf qoʻlda yozilgan sinfning asosiy sinfiga aylanadi, shuning uchun `label.py` belgilash eʼlon qilgan har bir
xususiyat va bolani koʻradi.

Komponentni import qiladigan kishi uchun uch shakl oʻzaro almashinuvchan:

| Shakl | Misol | Qachon |
|---|---|---|
| faqat belgilash | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | u faqat bolalarni eʼlon qiladi va joylashtiradi |
| faqat Python | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | u belgilash tili yaxshiroq ifodalaydigan hech narsani eʼlon qilmaydi |
| ikkalasi | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | uning bolalari bor *va* u chizadi yoki unga metodlar kerak |

## Ikki yarm

Belgilash yarmi:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

Qoʻlda yozilgan yarm belgilashdagi bilan bir xil sinf va bir xil asosiy sinfni nomlaydi, hech qachon generatsiya
qilingan sinfni emas:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- Qoʻlda yozilgan `__init__` avval `super().__init__(**kwargs)` ni chaqiradi; undan keyin `id` ga ega har bir bola
  mavjud boʻladi.
- Komponentning eʼlon qilingan xususiyatlari kalit soʻzli argumentlar sifatida keladi:
  `Label(text="~N~ame", link=entry)`. Notanish kalit soʻz istisno chiqaradi.
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) butun daraxt, jumladan hosila
  hujjatning bolalari ham mavjud boʻlgach, bir marta ishlaydi. Uni har bir bola kerak boʻlgan, lekin ilova kerak
  boʻlmagan ish uchun qayta aniqlang.
- Belgilash ifodalari oʻqiydigan xususiyat faqat Python da emas, belgilashda ham (`property`) eʼlon qilinishi
  kerak.

## Jildlar va `__init__.py`

Har bir komponent oʻz moduli nomi bilan atalgan jildga ega boʻladi, fayllar esa shu nomni takrorlaydi. Jildning
`__init__.py` fayli sinfni qayta eksport qiladi:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

Komponentlar paketi oʻzini bir marta, oʻzining `__init__.py` faylida roʻyxatdan oʻtkazadi, shunda uning
belgilashi import paytida topiladi:

```python
import navml

navml.register(__name__)
```

Komponentlar guruhlarga ajratilgan (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`).
Guruhning `__init__.py` faylida docstring boʻladi, boshqa hech narsa yoʻq: bitta komponentni import qilish uning
qoʻshnilarini import qilmasligi kerak, chunki hujjatni yigʻish u ishlatadigan komponentlarni import qiladi.

## Yigʻish

Istalgan `.nml` ni tahrirlagandan keyin qayta generatsiya qiling. Belgilash saqlaydigan har bir paketni nomlang:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` hech narsa yozmaydi va generatsiya qilingan fayl oʻz belgilashiga endi mos kelmasa, 1 kodi bilan
chiqadi. `.pyi` stub qoʻlda yozilgan yarmning metodlari va importlarini ham koʻchiradi, shuning uchun
komponentning `.py` faylini (yoki uning aralashmalaridan (mixin) birini) tahrirlash ham uni eskirtirishi mumkin: bundan keyin
ham qayta yigʻing.

- Generatsiya qilingan fayl `# navml: generated` bilan boshlanadi va faqat shunday boshlansagina qayta yoziladi.
- `*_nml.py` yoki `.pyi` ni hech qachon qoʻlda tahrirlamang; keyingi yigʻish ularni almashtiradi.
- Yalang `python -m navml build` faqat oʻrnatilgan `navml` paketini yigʻadi.

Xuddi shu yigʻish funksiya sifatida ham mavjud: [`navml.build.build()`](../../reference/navml/build.md#build).
Quyidagi misol komponentni vaqtinchalik paketda yigʻadi va undan foydalanadi:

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

## Komponentdan meros olish

Hujjat boshqa komponentdan har qanday sinf kabi meros oladi. Uning oʻz bolalari asosiy sinfnikidan keyin
quriladi, xususiyat satrlari esa asosiy sinf eʼlon qilgan narsalarni oʻrnatadi:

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

`modal_width: 52` asosiy sinf oʻz geometriyasini bogʻlaydigan xususiyatga qiymat beradi. Uning oʻrniga
`width: 52` deb yozish asosiy sinfning bogʻlashi ustidan qiymat bergan boʻlardi va istisno chiqarardi.

## Faqat Python dagi komponentlar

Belgilashi yoʻq komponent -- komponent jildidagi oddiy sinf, xuddi shunday `__init__.py` bilan. U kalit soʻzli
argumentlarni har qanday `Widget` kabi qabul qiladi:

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

## Katta sinfni mixinlarga boʻlish

Bitta faylga sigʻmaydigan darajada katta qoʻlda yozilgan yarm xususiyatlar (feature) boʻyicha komponent jildidagi
[`Mixin`](../../reference/navkit/widget.md#mixin) modullariga boʻlinadi. Har birida faqat metodlar boʻladi; holat,
`keys` va `checks` sinfda qoladi.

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

- Asosiy sinflar orasida mixinlar birinchi keladi; belgilashning asosiy sinfi oxirida turadi.
- Mixin `keys`, `checks`, `enables` yoki biror `reactive`/`computed` eʼlon qila olmaydi; bu import paytida rad
  etiladi.
- Har bir `on_*` metodi, boshqa joydagi kabi mixinda ham, `async def` boʻladi.
- Bir nechta mixin birgalikda ishlatadigan yordamchi funksiyalar sinfning `.py` fayliga emas, qoʻshni modulga
  (`helpers.py`) joylashtiriladi, aks holda import sikli hosil boʻlardi.
- Boʻlingan faqat Python dagi sinf (`.nml` siz) generatsiya qilingan `<stem>_surface.pyi` faylini oladi, uning
  mixinlari uni `TYPE_CHECKING` ostida `_Base` sifatida import qiladi; uni `navml build` yozadi.
