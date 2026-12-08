<!-- source: 2211cbe34092 -->
# Компоненти

Компонент — це один клас віджета, написаний розміткою, на Python або в обох. Ця сторінка пояснює, як поєднуються
половини, де лежать файли і як їх збирати.

## Файли

`navml/widgets/dialog/label/` містить компонент з обома половинами:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` дає об'єднаний клас. Під час імпорту згенерований клас стає базою
написаного вручну, тож `label.py` бачить кожну властивість і кожен дочірній віджет, які оголошує розмітка.

Для того, хто імпортує компонент, усі три форми взаємозамінні:

| Форма | Приклад | Коли |
|---|---|---|
| лише розмітка | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | він лише оголошує та розташовує дочірні віджети |
| лише Python | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | він не оголошує нічого, що розмітка сказала б краще |
| обидві | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | він має дочірні віджети *і* малює або потребує методів |

## Дві половини

Половина розмітки:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

Написана вручну половина називає той самий клас і ту саму базу, що й розмітка, ніколи не згенерований клас:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- Написаний вручну `__init__` спершу викликає `super().__init__(**kwargs)`; після цього існує кожен дочірній віджет
  з `id`.
- Оголошені властивості компонента надходять як іменовані аргументи: `Label(text="~N~ame", link=entry)`. Невідомий
  іменований аргумент викидає виняток.
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) виконується, щойно існує все дерево,
  включно з дочірніми віджетами похідного документа. Перевизначте його для роботи, якій потрібен кожен дочірній
  віджет, але не потрібен застосунок.
- Властивість, яку читають вирази розмітки, має бути оголошена в розмітці (`property`), а не лише в Python.

## Каталоги та `__init__.py`

Кожен компонент отримує каталог, названий за його модулем, і файли повторюють цю назву. `__init__.py` каталогу
реекспортує клас:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

Пакет компонентів реєструє себе один раз, у власному `__init__.py`, щоб його розмітку знаходили під час імпорту:

```python
import navml

navml.register(__name__)
```

Компоненти згруповано (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`). `__init__.py`
групи містить рядок документації і більше нічого: імпорт одного компонента не повинен імпортувати його сусідів, бо
збирання документа імпортує компоненти, які він використовує.

## Збирання

Після редагування будь-якого `.nml` згенеруйте код заново. Назвіть кожен пакет, що містить розмітку:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` нічого не записує й завершується з кодом 1, коли згенерований файл більше не відповідає своїй розмітці.
Заглушка `.pyi` також копіює методи та імпорти написаної вручну половини, тож редагування `.py` компонента (або однієї
з його домішок) теж може зробити її застарілою: після цього також перезберіть.

- Згенерований файл починається з `# navml: generated` і перезаписується лише тоді, коли так і є.
- Ніколи не редагуйте `*_nml.py` або `.pyi` вручну; наступне збирання їх замінить.
- Просто `python -m navml build` збирає лише встановлений пакет `navml`.

Те саме збирання доступне як функція, [`navml.build.build()`](../../reference/navml/build.md#build). Цей приклад
збирає компонент в одноразовому пакеті й використовує його:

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

## Успадкування від компонента

Документ успадковує від іншого компонента, як будь-який клас. Його власні дочірні віджети будуються після віджетів
бази, а його рядки властивостей задають те, що оголошує база:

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

`modal_width: 52` присвоює властивість, з якої база прив'язує свою геометрію. Якби натомість написати `width: 52`,
це було б присвоєння поверх прив'язки бази, і воно викинуло б виняток.

## Компоненти лише на Python

Компонент без розмітки — це звичайний клас у каталозі компонента з таким самим `__init__.py`. Він приймає іменовані
аргументи так само, як будь-який `Widget`:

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

## Розділення великого класу на домішки

Написану вручну половину, завелику для одного файлу, розділяють за функціями на модулі
[`Mixin`](../../reference/navkit/widget.md#mixin) (домішки) у каталозі компонента. Кожен містить лише методи; стан,
`keys` і `checks` лишаються в класі.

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

- Домішки йдуть першими серед баз; база розмітки — остання.
- Домішка не може оголошувати `keys`, `checks`, `enables` або будь-яке `reactive`/`computed`; це відхиляють під час
  імпорту.
- Кожен метод `on_*` — `async def`, у домішці так само, як будь-де.
- Допоміжні функції, спільні для кількох домішок, кладуть у сусідній модуль (`helpers.py`), а не в `.py` класу, бо
  це був би цикл імпортів.
- Розділений клас лише на Python (без `.nml`) отримує згенерований `<stem>_surface.pyi`, який його домішки
  імпортують як `_Base` під `TYPE_CHECKING`; його пише `navml build`.
