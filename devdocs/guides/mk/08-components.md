<!-- source: 2211cbe34092 -->
# Компоненти

Компонентата е една класа на виџет, напишана во јазикот за означување, во Python или во двата. Оваа страница
објаснува како се вклопуваат половините, каде одат датотеките и како се градат.

## Датотеките

`navml/widgets/dialog/label/` содржи компонента со двете половини:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` ја дава споената класа. При увозот генерираната класа станува основа
на рачно напишаната, па `label.py` го гледа секое својство и секое дете што го декларира означувањето.

Трите облици се заменливи за оној што ја увезува компонентата:

| Облик | Пример | Кога |
|---|---|---|
| само означување | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | само декларира и поставува деца |
| само Python | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | не декларира ништо што јазикот за означување би го кажал подобро |
| двете | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | има деца *и* исцртува, или му требаат методи |

## Двете половини

Половината со означување:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

Рачно напишаната половина ги именува истата класа и истата основа како означувањето, никогаш генерираната класа:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- Рачно напишан `__init__` најпрво повикува `super().__init__(**kwargs)`; по тоа постои секое дете со `id`.
- Декларираните својства на компонентата пристигнуваат како клучни аргументи: `Label(text="~N~ame", link=entry)`.
  Непознат клучен аргумент фрла исклучок.
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) се извршува штом постои целото дрво,
  вклучувајќи ги и децата на изведениот документ. Препокријте го за работа на која ѝ треба секое дете, но не и
  апликација.
- Својство што го читаат изразите во означувањето мора да биде декларирано во означувањето (`property`), а не само
  во Python.

## Папки и `__init__.py`

Секоја компонента добива папка именувана по нејзиниот модул, а датотеките го повторуваат тоа име. `__init__.py` на
папката ја реекспортира класата:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

Пакет со компоненти се регистрира себеси еднаш, во сопствениот `__init__.py`, за неговото означување да се најде
при увозот:

```python
import navml

navml.register(__name__)
```

Компонентите се групирани (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`).
`__init__.py` на групата содржи docstring и ништо друго: увезувањето една компонента не смее да ги увезе нејзините
соседи, бидејќи изградбата на документ ги увезува компонентите што тој ги користи.

## Изградба

По секоја измена на `.nml`, генерирајте одново. Именувајте го секој пакет што содржи означување:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` не запишува ништо и излегува со 1 кога генерирана датотека повеќе не одговара на своето означување.
Стабот `.pyi` ги копира и методите и увозите на рачно напишаната половина, па и измената на `.py` на компонентата
(или на некој од нејзините миксини) може да го направи застарен: изградете повторно и по тоа.

- Генерираната датотека започнува со `# navml: generated` и се презапишува само ако е така.
- Никогаш не уредувајте `*_nml.py` или `.pyi` рачно; следната изградба ги заменува.
- Голото `python -m navml build` го гради само инсталираниот пакет `navml`.

Истата изградба е и функција, [`navml.build.build()`](../../reference/navml/build.md#build). Ова гради компонента во
привремен пакет и ја користи:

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

## Изведување од компонента

Документот изведува од друга компонента како од која било класа. Неговите сопствени деца се градат по децата на
основата, а неговите редови со својства го поставуваат она што го декларира основата:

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

`modal_width: 52` доделува својство од кое основата ја врзува својата геометрија. Ако наместо тоа напишете
`width: 52`, тоа би доделило преку врзувањето на основата и би фрлило исклучок.

## Компоненти само во Python

Компонента без означување е обична класа во папка на компонента, со истиот `__init__.py`. Прима клучни аргументи
како секој `Widget`:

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

## Делење голема класа на миксини

Рачно напишана половина што е преголема за една датотека се дели по функционалност на модули
[`Mixin`](../../reference/navkit/widget.md#mixin) (миксини) во папката на компонентата. Секој содржи само методи;
состојбата, `keys` и `checks` остануваат во класата.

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

- Миксините доаѓаат први меѓу основите; основата од означувањето доаѓа последна.
- Миксинот не смее да декларира `keys`, `checks`, `enables` или каков било `reactive`/`computed`; тоа се одбива при
  увозот.
- Секој метод `on_*` е `async def`, во миксин како и насекаде.
- Помошните функции што ги делат неколку миксини одат во соседен модул (`helpers.py`), а не во `.py` на класата, што
  би било кружен увоз.
- Поделена класа само во Python (без `.nml`) добива генериран `<stem>_surface.pyi`, кој нејзините миксини го
  увезуваат како `_Base` под `TYPE_CHECKING`; го запишува `navml build`.
