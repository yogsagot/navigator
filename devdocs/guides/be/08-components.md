<!-- source: 2211cbe34092 -->
# Кампаненты

Кампанент — гэта адзін клас віджэта, напісаны ў разметцы, на Python або і там, і там. Гэта старонка апісвае, як
спалучаюцца паловы, дзе ляжаць файлы і як іх збіраць.

## Файлы

`navml/widgets/dialog/label/` утрымлівае кампанент з абедзвюма паловамі:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` дае аб'яднаны клас. Пры імпарце згенераваны клас становіцца базай
напісанага ўручную, таму `label.py` бачыць кожную ўласцівасць і кожны даччыны віджэт, якія абвяшчае разметка.

Для таго, хто імпартуе кампанент, тры формы ўзаемазамяняльныя:

| Форма | Прыклад | Калі |
|---|---|---|
| толькі разметка | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | ён толькі абвяшчае і размяшчае даччыныя віджэты |
| толькі Python | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | ён не абвяшчае нічога, што разметка выказала б лепш |
| абодва | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | у яго ёсць даччыныя віджэты *і* ён малюе або яму патрэбны метады |

## Дзве паловы

Палова ў разметцы:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

Напісаная ўручную палова называе той жа клас і тую ж базу, што і разметка, ніколі не згенераваны клас:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- Напісаны ўручную `__init__` спачатку выклікае `super().__init__(**kwargs)`; пасля гэтага існуе кожны даччыны
  віджэт з `id`.
- Абвешчаныя ўласцівасці кампанента прыходзяць як іменаваныя аргументы: `Label(text="~N~ame", link=entry)`.
  Невядомы іменаваны аргумент выклікае выключэнне.
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) выконваецца, калі ўжо існуе ўсё дрэва,
  уключна з даччынымі віджэтамі вытворнага дакумента. Перавызначце яго для работы, якой патрэбны ўсе даччыныя
  віджэты, але не праграма.
- Уласцівасць, якую чытаюць выразы разметкі, павінна быць абвешчана ў разметцы (`property`), а не толькі ў Python.

## Тэчкі і `__init__.py`

Кожны кампанент атрымлівае тэчку, названую па яго модулі, і файлы паўтараюць гэта імя. `__init__.py` тэчкі
рээкспартуе клас:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

Пакет кампанентаў рэгіструе сябе адзін раз, ва ўласным `__init__.py`, каб яго разметка знаходзілася пры імпарце:

```python
import navml

navml.register(__name__)
```

Кампаненты згрупаваны (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`). `__init__.py`
групы ўтрымлівае docstring і больш нічога: імпарт аднаго кампанента не павінен імпартаваць яго суседзяў, бо зборка
дакумента імпартуе кампаненты, якія ён выкарыстоўвае.

## Зборка

Пасля праўкі любога `.nml` перагенеруйце. Назавіце кожны пакет, які ўтрымлівае разметку:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` нічога не піша і завяршаецца з кодам 1, калі згенераваны файл больш не адпавядае сваёй разметцы. Стаб
`.pyi` таксама капіюе метады і імпарты напісанай уручную паловы, таму праўка `.py` кампанента (або аднаго з яго
дамешкаў) таксама можа зрабіць яго састарэлым: пасля гэтага таксама перазбярыце.

- Згенераваны файл пачынаецца з `# navml: generated` і перазапісваецца толькі тады, калі ён так пачынаецца.
- Ніколі не правіце `*_nml.py` або `.pyi` уручную; наступная зборка іх заменіць.
- Голы `python -m navml build` збірае толькі ўсталяваны пакет `navml`.

Тая ж зборка ёсць і функцыяй, [`navml.build.build()`](../../reference/navml/build.md#build). Наступны прыклад збірае
кампанент у часовым пакеце і выкарыстоўвае яго:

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

## Вытворныя ад кампанента

Дакумент вытворны ад іншага кампанента, як ад любога класа. Яго ўласныя даччыныя віджэты будуюцца пасля базавых, а
яго радкі ўласцівасцей задаюць тое, што абвяшчае база:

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

`modal_width: 52` прысвойвае ўласцівасць, з якой база прывязвае сваю геаметрыю. Калі б замест гэтага напісаць
`width: 52`, гэта было б прысвойванне па-над прывязкай базы, і яно выклікала б выключэнне.

## Кампаненты толькі на Python

Кампанент без разметкі — гэта звычайны клас у тэчцы кампанента, з такім жа `__init__.py`. Ён прымае іменаваныя
аргументы так, як і любы `Widget`:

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

## Падзел вялікага класа на дамешкі

Напісаная ўручную палова, занадта вялікая для аднаго файла, дзеліцца па функцыях на модулі-дамешкі (mixin)
[`Mixin`](../../reference/navkit/widget.md#mixin) у тэчцы кампанента. Кожны ўтрымлівае толькі метады; стан, `keys` і
`checks` застаюцца ў класе.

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

- Дамешкі ідуць першымі сярод баз; база з разметкі ідзе апошняй.
- Дамешак не можа абвяшчаць `keys`, `checks`, `enables` або любы `reactive`/`computed`; гэта адхіляецца пры імпарце.
- Кожны метад `on_*` — `async def`, у дамешку, як і ўсюды.
- Дапаможныя функцыі, агульныя для некалькіх дамешкаў, ідуць у суседні модуль (`helpers.py`), а не ў `.py` класа, бо
  гэта быў бы цыкл імпартаў.
- Падзелены клас толькі на Python (без `.nml`) атрымлівае згенераваны `<stem>_surface.pyi`, які яго дамешкі
  імпартуюць як `_Base` пры `TYPE_CHECKING`; яго піша `navml build`.
