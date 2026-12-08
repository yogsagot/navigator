<!-- source: 2211cbe34092 -->
# Компонентҳо

Компонент як синфи виҷет аст, ки бо нишонагузорӣ, бо Python ё бо ҳарду навишта шудааст. Ин саҳифа шарҳ медиҳад, ки
нимаҳо чӣ гуна ба ҳам мувофиқ меоянд, файлҳо куҷо мераванд ва онҳоро чӣ тавр бояд сохт.

## Файлҳо

`navml/widgets/dialog/label/` компонентеро бо ҳарду нима нигоҳ медорад:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` синфи якҷояшударо медиҳад. Ҳангоми воридот синфи тавлидшуда синфи
асосии синфи дастнавис мегардад, бинобар ин `label.py` ҳар хосият ва фарзандеро, ки нишонагузорӣ эълон мекунад, мебинад.

Барои касе, ки компонентро ворид мекунад, ҳар се шакл ивазшавандаанд:

| Шакл | Мисол | Кай |
|---|---|---|
| танҳо нишонагузорӣ | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | он танҳо эълон мекунад ва фарзандонро ҷой медиҳад |
| танҳо Python | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | он чизеро эълон намекунад, ки нишонагузорӣ беҳтар гӯяд |
| ҳарду | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | он фарзандон дорад *ва* мекашад, ё методҳо лозим дорад |

## Ду нима

Нимаи нишонагузорӣ:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

Нимаи дастнавис ҳамон синф ва ҳамон асосеро ном мебарад, ки нишонагузорӣ дорад, ҳеҷ гоҳ синфи тавлидшударо:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- `__init__`-и дастнавис аввал `super().__init__(**kwargs)`-ро даъват мекунад; пас аз он ҳар фарзанде, ки `id` дорад,
  вуҷуд дорад.
- Хосиятҳои эълоншудаи компонент ҳамчун аргументҳои калидӣ меоянд: `Label(text="~N~ame", link=entry)`. Аргументи
  калидии номаълум истисно мебарорад.
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) як бор иҷро мешавад, вақте ки тамоми дарахт,
  аз ҷумла фарзандони ҳуҷҷати ворис, вуҷуд дорад. Онро барои коре аз нав муайян кунед, ки ҳар фарзандро лозим дорад,
  вале барномаро не.
- Хосияте, ки ифодаҳои нишонагузорӣ мехонанд, бояд дар нишонагузорӣ (`property`) эълон шавад, на танҳо дар Python.

## Ҷузвдонҳо ва `__init__.py`

Ҳар компонент ҷузвдоне мегирад, ки бо номи модули он номгузорӣ шудааст, ва файлҳо ҳамон номро такрор мекунанд.
`__init__.py`-и ҷузвдон синфро аз нав содир мекунад:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

Бастаи компонентҳо худро як бор, дар `__init__.py`-и худ, сабт мекунад, то нишонагузории он ҳангоми воридот ёфт шавад:

```python
import navml

navml.register(__name__)
```

Компонентҳо гурӯҳбандӣ шудаанд (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`).
`__init__.py`-и гурӯҳ docstring дорад ва дигар ҳеҷ чиз: воридоти як компонент набояд ҳамсояҳои онро ворид кунад, зеро
сохтани ҳуҷҷат компонентҳоеро, ки истифода мебарад, ворид мекунад.

## Сохтан

Пас аз таҳрири ҳар `.nml` аз нав тавлид кунед. Ҳар бастаеро, ки нишонагузорӣ дорад, ном баред:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` ҳеҷ чиз наменависад ва вақте ки файли тавлидшуда дигар ба нишонагузории худ мувофиқ нест, бо 1 хориҷ
мешавад. Стаби `.pyi` инчунин методҳо ва воридоти нимаи дастнависро нусха мекунад, бинобар ин таҳрири `.py`-и компонент
(ё яке аз омехтаҳои он, mixin) низ метавонад онро кӯҳна кунад: пас аз он низ аз нав созед.

- Файли тавлидшуда бо `# navml: generated` оғоз мешавад ва танҳо дар ҳамон сурат аз нав навишта мешавад.
- Ҳеҷ гоҳ `*_nml.py` ё `.pyi`-ро дастӣ таҳрир накунед; сохтани навбатӣ онҳоро иваз мекунад.
- `python -m navml build`-и холис танҳо бастаи насбшудаи `navml`-ро месозад.

Ҳамин сохтан функсия низ ҳаст, [`navml.build.build()`](../../reference/navml/build.md#build). Ин мисол компонентро дар
бастаи муваққатӣ месозад ва онро истифода мебарад:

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

## Мерос гирифтан аз компонент

Ҳуҷҷат мисли ҳар синф аз компоненти дигар мерос мегирад. Фарзандони худи он пас аз фарзандони асос сохта мешаванд ва
сатрҳои хосияти он он чизеро муқаррар мекунанд, ки асос эълон мекунад:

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

`modal_width: 52` хосиятеро таъин мекунад, ки асос геометрияи худро аз он мепайвандад. Агар ба ҷояш `width: 52`
нависед, он бар болои пайвасти асос таъин мешуд ва истисно мебаровард.

## Компонентҳои танҳо Python

Компоненти бе нишонагузорӣ синфи оддӣ дар ҷузвдони компонент аст, бо ҳамон `__init__.py`. Он аргументҳои калидиро
ҳамон тавр мегирад, ки ҳар `Widget`:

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

## Тақсим кардани синфи калон ба омехтаҳо

Нимаи дастнависе, ки барои як файл хеле калон аст, аз рӯи хусусиятҳо ба модулҳои
[`Mixin`](../../reference/navkit/widget.md#mixin) дар ҷузвдони компонент тақсим карда мешавад. Ҳар
кадоме танҳо методҳо дорад; ҳолат, `keys` ва `checks` дар синф мемонанд.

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

- Омехтаҳо дар байни асосҳо аввал меоянд; асоси нишонагузорӣ охир меояд.
- Омехта наметавонад `keys`, `checks`, `enables` ё ягон `reactive`/`computed` эълон кунад; ин ҳангоми воридот рад
  карда мешавад.
- Ҳар методи `on_*` `async def` аст, дар омехта низ мисли ҳар ҷои дигар.
- Ёрирасонҳое, ки якчанд омехта мубодила мекунанд, ба модули ҳамсоя (`helpers.py`) мераванд, на ба `.py`-и синф, ки
  гардиши воридот (import cycle) мешуд.
- Синфи тақсимшудаи танҳо Python (бе `.nml`) `<stem>_surface.pyi`-и тавлидшуда мегирад, ки омехтаҳояш онро ҳамчун
  `_Base` дар зери `TYPE_CHECKING` ворид мекунанд; `navml build` онро менависад.
