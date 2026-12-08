<!-- source: 2211cbe34092 -->
# Компоненттер

Компонент -- белгилөөдө, Python'до же экөөндө тең жазылган бир виджет классы. Бул баракта жарымдар бири-бирине кантип
шайкеш келери, файлдар кайда жатары жана аларды кантип куруу керектиги айтылат.

## Файлдар

`navml/widgets/dialog/label/` эки жарымы тең бар компонентти камтыйт:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` бириктирилген классты берет. Импорттоодо түзүлгөн класс кол менен
жазылган класстын негизи болуп калат, ошондуктан `label.py` белгилөө жарыялаган ар бир касиетти жана баланы көрөт.

Компонентти импорттогон адам үчүн үч форма бири-бирин алмаштыра алат:

| Формасы | Мисал | Качан |
|---|---|---|
| белгилөө гана | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | ал балдарды жарыялап, жайгаштырат гана |
| Python гана | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | белгилөө жакшыраак айта турган эч нерсе жарыялабайт |
| экөө тең | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | анын балдары бар *жана* ал тартат, же методдор керек |

## Эки жарым

Белгилөө жарымы:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

Кол менен жазылган жарым белгилөөдөгүдөй эле классты жана ошол эле негизги классты атайт, эч качан түзүлгөн классты
эмес:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- Кол менен жазылган `__init__` адегенде `super().__init__(**kwargs)` чакырат; `id` бар ар бир бала андан кийин бар
  болот.
- Компоненттин жарыяланган касиеттери ачкыч сөз аргументтери катары келет: `Label(text="~N~ame", link=entry)`.
  Белгисиз ачкыч сөз өзгөчө кырдаал чыгарат.
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) бүт дарак, туунду документтин балдары да
  кошо, түзүлгөндөн кийин бир жолу аткарылат. Аны ар бир бала керек, бирок тиркеме керек эмес болгон иш үчүн кайра
  аныктаңыз.
- Белгилөөнүн туюнтмалары окуган касиет Python'до гана эмес, белгилөөдө (`property`) жарыяланышы керек.

## Папкалар жана `__init__.py`

Ар бир компонент өз модулунун атындагы папканы алат, ал эми файлдар ошол атты кайталайт. Папканын `__init__.py`
файлы классты кайра экспорттойт:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

Компоненттердин пакети өзүн бир жолу, өзүнүн `__init__.py` файлында каттайт, ошондуктан анын белгилөөсү импорттоодо
табылат:

```python
import navml

navml.register(__name__)
```

Компоненттер топторго бөлүнгөн (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`). Топтун
`__init__.py` файлы docstring гана камтыйт, башка эч нерсе жок: бир компонентти импорттоо анын кошуналарын импорттобошу
керек, анткени документти куруу ал колдонгон компоненттерди импорттойт.

## Куруу

Каалаган `.nml` файлын түзөткөндөн кийин кайра түзүңүз. Белгилөө камтыган ар бир пакетти атаңыз:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` эч нерсе жазбайт жана түзүлгөн файл мындан ары өз белгилөөсүнө дал келбесе 1 коду менен чыгат. `.pyi`
стабы кол менен жазылган жарымдын методдорун жана импортторун да көчүрөт, ошондуктан компоненттин `.py` файлын (же
анын аралашмаларынын бирин) түзөтүү да аны эскиртиши мүмкүн: андан кийин да кайра куруңуз.

- Түзүлгөн файл `# navml: generated` менен башталат жана ушундай башталса гана кайра жазылат.
- `*_nml.py` же `.pyi` файлдарын эч качан кол менен түзөтпөңүз; кийинки курулуш аларды алмаштырат.
- Жалаң `python -m navml build` орнотулган `navml` пакетин гана курат.

Ошол эле курулуш -- функция, [`navml.build.build()`](../../reference/navml/build.md#build). Бул мисал компонентти
убактылуу пакетте куруп, аны колдонот:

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

## Компоненттен туундулоо

Документ башка компоненттен каалаган класстай эле туундуланат. Анын өз балдары негизги класстын балдарынан кийин
курулат, ал эми анын касиет саптары негизги класс жарыялаган нерселерди орнотот:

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

`modal_width: 52` негизги класс өз геометриясын байланыштырган касиетке маани ыйгарат. Анын ордуна `width: 52` деп
жазуу негизги класстын байланыштыруусунун үстүнө маани ыйгарып, өзгөчө кырдаал чыгармак.

## Python гана компоненттер

Белгилөөсү жок компонент -- компонент папкасындагы ошол эле `__init__.py` менен кадимки класс. Ал ачкыч сөз
аргументтерин каалаган `Widget` сыяктуу эле алат:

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

## Чоң классты аралашмаларга бөлүү

Бир файлга батпаган кол менен жазылган жарым функциялары боюнча компонент папкасындагы
[`Mixin`](../../reference/navkit/widget.md#mixin) модулдарына, башкача айтканда аралашмаларга (mixin), бөлүнөт. Ар бири методдорду гана
камтыйт; абал, `keys` жана `checks` класста калат.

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

- Негизги класстардын ичинде аралашмалар биринчи келет; белгилөөнүн негизги классы акыркы келет.
- Аралашма `keys`, `checks`, `enables` же эч кандай `reactive`/`computed` жарыялай албайт; бул импорттоодо четке
  кагылат.
- Ар бир `on_*` методу башка жердегидей эле аралашмада да `async def` болот.
- Бир нече аралашма бөлүшкөн жардамчы функциялар класстын `.py` файлына эмес, жанындагы модулга (`helpers.py`)
  жайгашат, антпесе импорттордун циклы пайда болмок.
- Бөлүнгөн Python гана класс (`.nml` жок) түзүлгөн `<stem>_surface.pyi` файлын алат, аны анын аралашмалары
  `TYPE_CHECKING` астында `_Base` катары импорттойт; аны `navml build` жазат.
