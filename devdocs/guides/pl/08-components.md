<!-- source: 2211cbe34092 -->
# Komponenty

Komponent to jedna klasa widżetu, napisana w znacznikach, w Pythonie albo w obu. Ta strona opisuje, jak łączą się
połowy, gdzie trafiają pliki i jak je zbudować.

## Pliki

`navml/widgets/dialog/label/` zawiera komponent z obiema połowami:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` daje połączoną klasę. Przy imporcie wygenerowana klasa staje się bazą
klasy pisanej ręcznie, więc `label.py` widzi każdą właściwość i każde dziecko zadeklarowane w znacznikach.

Dla tego, kto importuje komponent, trzy postacie są wymienne:

| Postać | Przykład | Kiedy |
|---|---|---|
| tylko znaczniki | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | tylko deklaruje i rozmieszcza dzieci |
| tylko Python | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | nie deklaruje niczego, co znaczniki wyraziłyby lepiej |
| obie | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | ma dzieci *i* rysuje albo potrzebuje metod |

## Dwie połowy

Połowa w znacznikach:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

Ręcznie pisana połowa nazywa tę samą klasę i tę samą bazę co znaczniki, nigdy klasę wygenerowaną:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- Ręcznie pisany `__init__` najpierw wywołuje `super().__init__(**kwargs)`; po tym wywołaniu istnieje każde dziecko
  z `id`.
- Zadeklarowane właściwości komponentu przychodzą jako argumenty nazwane: `Label(text="~N~ame", link=entry)`.
  Nieznany argument nazwany zgłasza wyjątek.
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) wykonuje się, gdy istnieje całe drzewo,
  łącznie z dziećmi dokumentu pochodnego. Należy ją przesłonić dla pracy, która potrzebuje wszystkich dzieci, ale nie
  aplikacji.
- Właściwość, którą czytają wyrażenia znaczników, musi być zadeklarowana w znacznikach (`property`), a nie tylko w
  Pythonie.

## Katalogi i `__init__.py`

Każdy komponent dostaje katalog nazwany od swojego modułu, a pliki powtarzają tę nazwę. `__init__.py` katalogu
reeksportuje klasę:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

Pakiet komponentów rejestruje się raz, we własnym `__init__.py`, aby jego znaczniki były znajdowane przy imporcie:

```python
import navml

navml.register(__name__)
```

Komponenty są pogrupowane (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`).
`__init__.py` grupy zawiera docstring i nic więcej: import jednego komponentu nie może importować jego sąsiadów, bo
budowanie dokumentu importuje komponenty, których używa.

## Budowanie

Po edycji dowolnego `.nml` należy wygenerować kod ponownie. Trzeba podać każdy pakiet zawierający znaczniki:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` niczego nie zapisuje i kończy się kodem 1, gdy wygenerowany plik nie pasuje już do swoich znaczników.
Zaślepka `.pyi` kopiuje też metody i importy ręcznie pisanej połowy, więc edycja `.py` komponentu (lub jednej z jego
domieszek, mixin) także może sprawić, że będzie nieaktualna: po niej również należy przebudować.

- Wygenerowany plik zaczyna się od `# navml: generated` i jest nadpisywany tylko wtedy, gdy tak się zaczyna.
- Nigdy nie należy ręcznie edytować `*_nml.py` ani `.pyi`; następne budowanie je zastąpi.
- Samo `python -m navml build` buduje tylko zainstalowany pakiet `navml`.

To samo budowanie jest funkcją, [`navml.build.build()`](../../reference/navml/build.md#build). Ten przykład buduje
komponent w jednorazowym pakiecie i go używa:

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

## Dziedziczenie po komponencie

Dokument dziedziczy po innym komponencie jak po każdej klasie. Jego własne dzieci są budowane po dzieciach bazy, a
jego wiersze właściwości ustawiają to, co deklaruje baza:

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

`modal_width: 52` przypisuje właściwość, z której baza wiąże swoją geometrię. Napisanie zamiast tego `width: 52`
przypisałoby wartość ponad wiązaniem bazy i zgłosiło wyjątek.

## Komponenty tylko w Pythonie

Komponent bez znaczników to zwykła klasa w katalogu komponentu, z takim samym `__init__.py`. Przyjmuje argumenty
nazwane tak jak każdy `Widget`:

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

## Podział dużej klasy na domieszki

Ręcznie pisana połowa zbyt duża na jeden plik jest dzielona według funkcji na moduły
[`Mixin`](../../reference/navkit/widget.md#mixin) (domieszek) w katalogu komponentu. Każdy zawiera tylko metody; stan,
`keys` i `checks` zostają w klasie.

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

- Domieszki są pierwsze wśród baz; baza ze znaczników jest ostatnia.
- Domieszka nie może deklarować `keys`, `checks`, `enables` ani żadnego `reactive`/`computed`; jest to odrzucane przy
  imporcie.
- Każda metoda `on_*` jest `async def`, w domieszce tak samo jak wszędzie.
- Pomocnicze funkcje współdzielone przez kilka domieszek trafiają do modułu obok (`helpers.py`), a nie do `.py`
  klasy, co byłoby cyklem importów.
- Podzielona klasa tylko w Pythonie (bez `.nml`) dostaje wygenerowany `<stem>_surface.pyi`, który jej domieszki
  importują jako `_Base` pod `TYPE_CHECKING`; zapisuje go `navml build`.
