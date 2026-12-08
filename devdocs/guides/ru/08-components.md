<!-- source: 2211cbe34092 -->
# Компоненты

Компонент — это один класс виджета, написанный в разметке, на Python или и так, и так. На этой странице описано, как
сочетаются половины, где лежат файлы и как их собирать.

## Файлы

`navml/widgets/dialog/label/` содержит компонент с обеими половинами:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` даёт объединённый класс. При импорте сгенерированный класс становится
базой написанного вручную, поэтому `label.py` видит каждое свойство и каждый дочерний виджет, которые объявляет
разметка.

Для того, кто импортирует компонент, все три формы взаимозаменяемы:

| Форма | Пример | Когда |
|---|---|---|
| только разметка | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | он только объявляет и размещает дочерние виджеты |
| только Python | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | он не объявляет ничего, что разметка выразила бы лучше |
| обе | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | у него есть дочерние виджеты *и* он рисует, или ему нужны методы |

## Две половины

Половина в разметке:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

Написанная вручную половина называет тот же класс и ту же базу, что и разметка, и никогда — сгенерированный класс:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- Написанный вручную `__init__` первым делом вызывает `super().__init__(**kwargs)`; после этого существует каждый
  дочерний виджет с `id`.
- Объявленные свойства компонента приходят как именованные аргументы: `Label(text="~N~ame", link=entry)`. Неизвестный
  именованный аргумент выбрасывает исключение.
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) выполняется, когда существует всё дерево,
  включая дочерние виджеты производного документа. Переопределите его для работы, которой нужен каждый дочерний
  виджет, но не нужно приложение.
- Свойство, которое читают выражения разметки, должно быть объявлено в разметке (`property`), а не только в Python.

## Каталоги и `__init__.py`

Каждый компонент получает каталог, названный по его модулю, и файлы повторяют это имя. `__init__.py` каталога
реэкспортирует класс:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

Пакет компонентов регистрирует себя один раз, в собственном `__init__.py`, чтобы его разметка находилась при
импорте:

```python
import navml

navml.register(__name__)
```

Компоненты сгруппированы (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`).
`__init__.py` группы содержит строку документации и больше ничего: импорт одного компонента не должен импортировать
его соседей, потому что сборка документа импортирует компоненты, которые он использует.

## Сборка

После правки любого `.nml` сгенерируйте код заново. Назовите каждый пакет, в котором есть разметка:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` ничего не пишет и завершается с кодом 1, когда сгенерированный файл больше не соответствует своей разметке.
Заглушка `.pyi` также копирует методы и импорты написанной вручную половины, поэтому правка `.py` компонента (или
одной из его примесей) тоже может сделать её устаревшей: после этого тоже пересоберите.

- Сгенерированный файл начинается с `# navml: generated` и перезаписывается, только если это так.
- Никогда не правьте `*_nml.py` или `.pyi` вручную; следующая сборка их заменит.
- Голый `python -m navml build` собирает только установленный пакет `navml`.

Та же сборка доступна как функция, [`navml.build.build()`](../../reference/navml/build.md#build). Этот пример собирает
компонент во временном пакете и использует его:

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

## Наследование от компонента

Документ наследует от другого компонента, как любой класс. Его собственные дочерние виджеты строятся после дочерних
виджетов базы, а его строки свойств задают то, что объявляет база:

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

`modal_width: 52` присваивает свойство, из которого база привязывает свою геометрию. Если вместо этого написать
`width: 52`, это будет присваивание поверх привязки базы, и оно выбросит исключение.

## Компоненты только на Python

Компонент без разметки — обычный класс в каталоге компонента, с таким же `__init__.py`. Он принимает именованные
аргументы так же, как любой `Widget`:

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

## Разделение большого класса на примеси

Написанная вручную половина, слишком большая для одного файла, разделяется по функциям на модули-примеси (mixin,
[`Mixin`](../../reference/navkit/widget.md#mixin)) в каталоге компонента. Каждый содержит только методы; состояние,
`keys` и `checks` остаются в классе.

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

- Примеси идут первыми среди баз; база из разметки — последней.
- Примесь не может объявлять `keys`, `checks`, `enables` или какое-либо `reactive`/`computed`; это отвергается при
  импорте.
- Каждый метод `on_*` — `async def`, в примеси так же, как везде.
- Вспомогательные функции, общие для нескольких примесей, помещаются в соседний модуль (`helpers.py`), а не в `.py`
  класса, что дало бы циклический импорт.
- Разделённый класс только на Python (без `.nml`) получает сгенерированный `<stem>_surface.pyi`, который его примеси
  импортируют как `_Base` под `TYPE_CHECKING`; его пишет `navml build`.
