<!-- source: 2211cbe34092 -->
# Компоненттер

Компонент — белгілеу тілінде, Python-да немесе екеуінде де жазылған бір виджет класы. Бұл бет жартылардың бір-біріне
қалай сәйкес келетінін, файлдардың қайда орналасатынын және оларды қалай құрастыру керегін қамтиды.

## Файлдар

`navml/widgets/dialog/label/` екі жартысы бар компонентті ұстайды:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` біріктірілген класты береді. Импорттау кезінде генерацияланған класс
қолмен жазылғанының базасына айналады, сондықтан `label.py` белгілеу жариялайтын әр қасиет пен еншілес виджетті
көреді.

Компонентті импорттайтын кім болса да, үш пішіннің бір-бірінен айырмашылығы жоқ:

| Пішіні | Мысал | Қашан |
|---|---|---|
| тек белгілеу | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | ол тек еншілес виджеттерді жариялап, орналастырады |
| тек Python | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | белгілеу жақсырақ айтатын ештеңе жарияламайды |
| екеуі де | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | оның еншілес виджеттері бар *әрі* ол сызады немесе оған әдістер керек |

## Екі жартысы

Белгілеу жартысы:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

Қолмен жазылған жартысы белгілеудегідей сол класты және сол базаны атайды, ешқашан генерацияланған класты емес:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- Қолмен жазылған `__init__` алдымен `super().__init__(**kwargs)` шақырады; одан кейін `id` бар әр еншілес виджет бар
  болады.
- Компоненттің жарияланған қасиеттері кілт сөз аргументтері ретінде келеді: `Label(text="~N~ame", link=entry)`.
  Белгісіз кілт сөз ерекше жағдай лақтырады.
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) бүкіл ағаш, туынды құжаттың еншілес
  виджеттерін қоса, пайда болғаннан кейін бір рет орындалады. Оны әр еншілес виджет керек, бірақ қолданба керек емес
  жұмыс үшін қайта анықтаңыз.
- Белгілеудің өрнектері оқитын қасиет тек Python-да емес, белгілеуде (`property`) жариялануы керек.

## Бумалар және `__init__.py`

Әр компонент өз модулінің атымен аталған бума алады, ал файлдар сол атты қайталайды. Буманың `__init__.py` файлы
класты қайта экспорттайды:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

Компоненттер пакеті өзін бір рет, өзінің `__init__.py` файлында тіркейді, сонда оның белгілеуі импорттау кезінде
табылады:

```python
import navml

navml.register(__name__)
```

Компоненттер топтастырылады (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`). Топтың
`__init__.py` файлында docstring ғана болады, басқа ештеңе емес: бір компонентті импорттау оның көршілерін
импорттамауы керек, өйткені құжатты құрастыру ол пайдаланатын компоненттерді импорттайды.

## Құрастыру

Кез келген `.nml` өңделгеннен кейін қайта генерациялаңыз. Белгілеуі бар әр пакетті атаңыз:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` ештеңе жазбайды және генерацияланған файл өз белгілеуіне енді сәйкес келмегенде 1 кодымен шығады. `.pyi`
стабы қолмен жазылған жартының әдістері мен импорттарын да көшіреді, сондықтан компоненттің `.py` файлын (немесе
оның қоспаларының (mixin) бірін) өңдеу де оны ескіртуі мүмкін: одан кейін де қайта құрастырыңыз.

- Генерацияланған файл `# navml: generated` жолымен басталады және тек солай басталса ғана қайта жазылады.
- `*_nml.py` немесе `.pyi` файлдарын ешқашан қолмен өңдемеңіз; келесі құрастыру оларды алмастырады.
- Жалаң `python -m navml build` тек орнатылған `navml` пакетін құрастырады.

Сол құрастыру — функция да: [`navml.build.build()`](../../reference/navml/build.md#build). Мына мысал компонентті
уақытша пакетте құрастырып, оны пайдаланады:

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

## Компоненттен туындау

Құжат басқа компоненттен кез келген класс сияқты туындайды. Оның өз еншілес виджеттері базаныкінен кейін
құрастырылады, ал оның қасиет жолдары база жариялағанды орнатады:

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

`modal_width: 52` база өз геометриясын байлайтын қасиетке мән меншіктейді. Оның орнына `width: 52` деп жазу базаның
байлауының үстінен мән меншіктеп, ерекше жағдай лақтырар еді.

## Тек Python-дағы компоненттер

Белгілеуі жоқ компонент — компонент бумасындағы кәдімгі класс, сол `__init__.py` файлымен. Ол кілт сөз
аргументтерін кез келген `Widget` сияқты қабылдайды:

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

## Үлкен класты қоспаларға бөлу

Бір файлға сыймайтын тым үлкен қолмен жазылған жартысы мүмкіндіктер бойынша компонент бумасындағы
[`Mixin`](../../reference/navkit/widget.md#mixin) модульдеріне бөлінеді. Әрқайсысы тек әдістерді ұстайды; күй, `keys`
және `checks` класта қалады.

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

- Базалар тізімінде қоспалар бірінші келеді; белгілеудің базасы соңғы болады.
- Қоспа `keys`, `checks`, `enables` немесе қандай да бір `reactive`/`computed` жариялай алмайды; бұл импорттау
  кезінде қабылданбайды.
- Әр `on_*` әдісі — `async def`, басқа жердегідей қоспада да.
- Бірнеше қоспа ортақ пайдаланатын көмекші функциялар кластың `.py` файлына емес, көрші модульге (`helpers.py`)
  орналастырылады, әйтпесе импорт циклі пайда болар еді.
- Бөлінген тек Python-дағы класс (`.nml` жоқ) генерацияланған `<stem>_surface.pyi` алады, оны оның қоспалары
  `TYPE_CHECKING` астында `_Base` ретінде импорттайды; оны `navml build` жазады.
