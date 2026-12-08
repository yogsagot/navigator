<!-- source: 2211cbe34092 -->
# Компоненте

Компонента је једна класа виџета, написана у означавању (markup), у Python-у или у оба. Ова страница описује како се
половине уклапају, где иду датотеке и како се граде.

## Датотеке

`navml/widgets/dialog/label/` садржи компоненту са обе половине:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` даје спојену класу. При увозу генерисана класа постаје основна класа
ручно писане, тако да `label.py` види свако својство и дете које означавање декларише.

Ова три облика су међусобно заменљива за онога ко увози компоненту:

| Облик | Пример | Када |
|---|---|---|
| само означавање | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | само декларише и поставља децу |
| само Python | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | не декларише ништа што би означавање боље изразило |
| оба | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | има децу *и* исцртава, или су јој потребне методе |

## Две половине

Половина у означавању:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

Ручно писана половина именује исту класу и исту основну класу као означавање, никада генерисану класу:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- Ручно писани `__init__` најпре позива `super().__init__(**kwargs)`; после тога постоји свако дете са `id`.
- Декларисана својства компоненте стижу као именовани аргументи: `Label(text="~N~ame", link=entry)`. Непознат
  именовани аргумент баца изузетак.
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) се извршава када постоји цело стабло,
  укључујући децу изведеног документа. Предефинишите је за посао коме је потребно свако дете, али не и апликација.
- Својство које читају изрази из означавања мора бити декларисано у означавању (`property`), а не само у Python-у.

## Фасцикле и `__init__.py`

Свака компонента добија фасциклу названу по свом модулу, а датотеке понављају то име. `__init__.py` фасцикле
поново извози класу:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

Пакет компоненти региструје се једном, у сопственом `__init__.py`, тако да се његово означавање пронађе при увозу:

```python
import navml

navml.register(__name__)
```

Компоненте су груписане (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`). `__init__.py`
групе садржи docstring и ништа друго: увоз једне компоненте не сме да увезе њене суседе, јер изградња документа
увози компоненте које он користи.

## Изградња

После измене било које `.nml` датотеке поново генеришите код. Наведите сваки пакет који садржи означавање:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` не пише ништа и завршава са кодом 1 када генерисана датотека више не одговара свом означавању. Стаб `.pyi`
преписује и методе и увозе ручно писане половине, па измена `.py` датотеке компоненте (или неког од њених миксина)
такође може да га учини застарелим: и после тога поново изградите.

- Генерисана датотека почиње са `# navml: generated` и преписује се само ако тако почиње.
- Никада не мењајте `*_nml.py` или `.pyi` ручно; следећа изградња их замењује.
- Само `python -m navml build`, без аргумената, гради само инсталирани пакет `navml`.

Иста изградња је и функција, [`navml.build.build()`](../../reference/navml/build.md#build). Ово гради компоненту у
привременом пакету и користи је:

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

## Извођење из компоненте

Документ се изводи из друге компоненте као и свака класа. Његова сопствена деца граде се после деце основне класе,
а његови редови својстава постављају оно што основна класа декларише:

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

`modal_width: 52` додељује својство из кога основна класа везује своју геометрију. Да напишете `width: 52`, то би
била додела преко везивања основне класе и бацила би изузетак.

## Компоненте само у Python-у

Компонента без означавања је обична класа у фасцикли компоненте, са истим `__init__.py`. Прима именоване аргументе
као и сваки `Widget`:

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

## Подела велике класе на миксине

Ручно писана половина превелика за једну датотеку дели се по функцијама на модуле
[`Mixin`](../../reference/navkit/widget.md#mixin) у фасцикли компоненте. Сваки садржи само методе; стање, `keys` и
`checks` остају у класи.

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

- Миксини (mixins) долазе први међу основним класама; основна класа из означавања долази последња.
- Миксин не сме да декларише `keys`, `checks`, `enables` нити било који `reactive`/`computed`; то се одбија при
  увозу.
- Свака метода `on_*` је `async def`, у миксину као и било где.
- Помоћне функције које дели више миксина иду у суседни модул (`helpers.py`), а не у `.py` класе, што би био
  циклус увоза.
- Подељена класа само у Python-у (без `.nml`) добија генерисани `<stem>_surface.pyi`, који њени миксини увозе као
  `_Base` под `TYPE_CHECKING`; пише га `navml build`.
