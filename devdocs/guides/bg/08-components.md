<!-- source: 2211cbe34092 -->
# Компоненти

Компонентът е един клас уиджет, написан на маркиране, на Python или и на двете. Тази страница описва как се съчетават
двете половини, къде отиват файловете и как се компилират.

## Файловете

`navml/widgets/dialog/label/` съдържа компонент с двете половини:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` дава слетия клас. При импортиране генерираният клас става базов клас
на ръчно написания, така че `label.py` вижда всяко свойство и дъщерен уиджет, които маркирането декларира.

Трите форми са взаимозаменяеми за този, който импортира компонента:

| Форма | Пример | Кога |
|---|---|---|
| само маркиране | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | само декларира и разполага дъщерни уиджети |
| само Python | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | не декларира нищо, което маркирането би казало по-добре |
| и двете | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | има дъщерни уиджети *и* рисува или има нужда от методи |

## Двете половини

Половината на маркирането:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

Ръчно написаната половина назовава същия клас и същата база като маркирането, никога генерирания клас:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- Ръчно написаният `__init__` първо извиква `super().__init__(**kwargs)`; след това всеки дъщерен уиджет с `id`
  съществува.
- Декларираните свойства на компонента пристигат като именувани аргументи: `Label(text="~N~ame", link=entry)`.
  Непознат именуван аргумент хвърля изключение.
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) се изпълнява, щом цялото дърво
  съществува, включително дъщерните уиджети на производен документ. Предефинирайте го за работа, която се нуждае от
  всеки дъщерен уиджет, но не и от приложение.
- Свойство, което изразите на маркирането четат, трябва да е декларирано в маркирането (`property`), а не само в
  Python.

## Папки и `__init__.py`

Всеки компонент получава папка, наречена на модула му, и файловете повтарят това име. `__init__.py` на папката
реекспортира класа:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

Пакет от компоненти се регистрира веднъж, в собствения си `__init__.py`, така че маркирането му се намира при
импортиране:

```python
import navml

navml.register(__name__)
```

Компонентите са групирани (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`).
`__init__.py` на групата съдържа docstring и нищо друго: импортирането на един компонент не бива да импортира
съседите му, защото компилирането на документ импортира компонентите, които той използва.

## Компилиране

След редакция на който и да е `.nml` генерирайте отново. Посочете всеки пакет, който съдържа маркиране:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` не записва нищо и излиза с код 1, когато генериран файл вече не съответства на маркирането си. Заготовката
(stub) `.pyi` копира и методите и импортиранията на ръчно написаната половина, така че редакцията на `.py` на
компонента (или на някой от миксините (mixin) му) също може да я направи остаряла: компилирайте отново и след това.

- Генерираният файл започва с `# navml: generated` и се презаписва само ако започва така.
- Никога не редактирайте `*_nml.py` или `.pyi` на ръка; следващото компилиране ги заменя.
- Самото `python -m navml build` компилира само инсталирания пакет `navml`.

Същото компилиране е и функция, [`navml.build.build()`](../../reference/navml/build.md#build). Следният пример
компилира компонент във временен пакет и го използва:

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

## Наследяване от компонент

Документ наследява друг компонент като всеки клас. Собствените му дъщерни уиджети се изграждат след тези на базата,
а редовете му със свойства задават това, което базата декларира:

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

`modal_width: 52` присвоява свойство, от което базата обвързва геометрията си. Ако вместо това напишете `width: 52`,
ще присвоите върху обвързването на базата и ще бъде хвърлено изключение.

## Компоненти само на Python

Компонент без маркиране е обикновен клас в папка на компонент, със същия `__init__.py`. Той приема именувани
аргументи, както всеки `Widget`:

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

## Разделяне на голям клас на миксини

Ръчно написана половина, твърде голяма за един файл, се разделя по функции на модули с миксини
([`Mixin`](../../reference/navkit/widget.md#mixin)) в папката на компонента. Всеки съдържа само методи; състоянието,
`keys` и `checks` остават в класа.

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

- Миксините са първи сред базовите класове; базата на маркирането е последна.
- Миксинът не може да декларира `keys`, `checks`, `enables` или какъвто и да е `reactive`/`computed`; това се
  отхвърля при импортиране.
- Всеки метод `on_*` е `async def`, в миксин както навсякъде.
- Помощните функции, които няколко миксина споделят, отиват в съседен модул (`helpers.py`), а не в `.py` на класа,
  което би създало цикъл на импортирания.
- Разделен клас само на Python (без `.nml`) получава генериран `<stem>_surface.pyi`, който миксините му импортират
  като `_Base` под `TYPE_CHECKING`; `navml build` го записва.
