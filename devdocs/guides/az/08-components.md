<!-- source: 2211cbe34092 -->
# Komponentlər

Komponent nişanlamada, Python-da və ya hər ikisində yazılmış bir vidcet sinfidir. Bu səhifə yarıların bir-birinə necə uyğun gəldiyini, faylların harada yerləşdiyini və onların necə yığıldığını izah edir.

## Fayllar

`navml/widgets/dialog/label/` hər iki yarısı olan komponenti saxlayır:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` birləşdirilmiş sinfi verir. İdxal zamanı generasiya olunmuş sinif əl ilə yazılmış sinfin baza sinfinə çevrilir, buna görə `label.py` nişanlamanın elan etdiyi hər xassəni və uşaq vidceti görür.

Komponenti idxal edən üçün üç forma bir-birini əvəz edə bilir:

| Forma | Nümunə | Nə vaxt |
|---|---|---|
| yalnız nişanlama | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | yalnız uşaq vidcetləri elan edir və yerləşdirir |
| yalnız Python | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | nişanlamanın daha yaxşı ifadə edəcəyi heç nə elan etmir |
| hər ikisi | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | həm uşaq vidcetləri var, *həm də* çəkir və ya metodlara ehtiyacı var |

## İki yarı

Nişanlama yarısı:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

Əl ilə yazılmış yarı nişanlamadakı ilə eyni sinfi və eyni baza sinfini adlandırır, heç vaxt generasiya olunmuş sinfi yox:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- Əl ilə yazılmış `__init__` əvvəlcə `super().__init__(**kwargs)` çağırır; ondan sonra `id`-si olan hər uşaq vidcet mövcuddur.
- Komponentin elan olunmuş xassələri açar söz arqumentləri kimi gəlir: `Label(text="~N~ame", link=entry)`. Naməlum açar söz istisna atır.
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) bütün ağac, törəmə sənədin uşaq vidcetləri də daxil olmaqla, mövcud olduqdan sonra bir dəfə icra olunur. Hər uşaq vidcetə ehtiyacı olan, lakin tətbiq tələb etməyən iş üçün onu yenidən təyin edin.
- Nişanlamanın ifadələrinin oxuduğu xassə yalnız Python-da deyil, nişanlamada da elan olunmalıdır (`property`).

## Qovluqlar və `__init__.py`

Hər komponent öz modulunun adını daşıyan qovluq alır və fayllar bu adı təkrarlayır. Qovluğun `__init__.py` faylı sinfi yenidən ixrac edir:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

Komponentlər paketi özünü bir dəfə, öz `__init__.py` faylında qeydiyyata alır ki, onun nişanlaması idxal zamanı tapılsın:

```python
import navml

navml.register(__name__)
```

Komponentlər qruplaşdırılır (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`). Qrupun `__init__.py` faylında sənədləşdirmə sətrindən (docstring) başqa heç nə olmur: bir komponentin idxalı onun qonşularını idxal etməməlidir, çünki sənədin yığılması onun istifadə etdiyi komponentləri idxal edir.

## Yığma

İstənilən `.nml` faylını redaktə etdikdən sonra yenidən generasiya edin. Nişanlama saxlayan hər paketin adını çəkin:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` heç nə yazmır və generasiya olunmuş fayl artıq nişanlamasına uyğun gəlmədikdə 1 koduyla çıxır. `.pyi` stub faylı əl ilə yazılmış yarının metodlarını və idxallarını da köçürür, buna görə komponentin `.py` faylını (və ya onun mixin-lərindən birini) redaktə etmək də onu köhnəldə bilər: bundan sonra da yenidən yığın.

- Generasiya olunmuş fayl `# navml: generated` ilə başlayır və yalnız belə başladıqda üzərinə yazılır.
- `*_nml.py` və ya `.pyi` fayllarını heç vaxt əl ilə redaktə etməyin; növbəti yığma onları əvəz edir.
- Sadəcə `python -m navml build` yalnız quraşdırılmış `navml` paketini yığır.

Eyni yığma həm də funksiyadır: [`navml.build.build()`](../../reference/navml/build.md#build). Bu nümunə komponenti müvəqqəti paketdə yığır və ondan istifadə edir:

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

## Komponentdən törəmək

Sənəd başqa komponentdən istənilən sinif kimi törəyir. Onun öz uşaq vidcetləri baza sinfininkilərdən sonra qurulur, xassə sətirləri isə baza sinfin elan etdiklərini təyin edir:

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

`modal_width: 52` baza sinfin həndəsəsini bağladığı xassəyə qiymət mənimsədir. Bunun əvəzinə `width: 52` yazmaq baza sinfin bağlamasının üzərinə qiymət mənimsədərdi və istisna atardı.

## Yalnız Python-da olan komponentlər

Nişanlaması olmayan komponent komponent qovluğundakı adi sinifdir və eyni `__init__.py` faylına malikdir. O, açar söz arqumentlərini istənilən `Widget` kimi qəbul edir:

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

## Böyük sinfi mixin-lərə bölmək

Bir fayla sığmayacaq qədər böyük olan əl ilə yazılmış yarı funksiyalara görə komponent qovluğundakı [`Mixin`](../../reference/navkit/widget.md#mixin) (qarışıq sinif) modullarına bölünür. Hər biri yalnız metodlar saxlayır; vəziyyət, `keys` və `checks` sinifdə qalır.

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

- Baza siniflərində əvvəlcə mixin-lər gəlir; nişanlamanın baza sinfi sonuncu olur.
- Mixin `keys`, `checks`, `enables` və ya hər hansı `reactive`/`computed` elan edə bilməz; bu, idxal zamanı rədd edilir.
- Hər `on_*` metodu, hər yerdə olduğu kimi mixin-də də, `async def`-dir.
- Bir neçə mixin-in paylaşdığı köməkçi funksiyalar sinfin `.py` faylına deyil, qonşu modula (`helpers.py`) yazılır, əks halda idxal dövrü yaranardı.
- Bölünmüş yalnız-Python sinfi (`.nml` olmadan) generasiya olunmuş `<stem>_surface.pyi` faylı alır; onun mixin-ləri onu `TYPE_CHECKING` altında `_Base` kimi idxal edir. Onu `navml build` yazır.
