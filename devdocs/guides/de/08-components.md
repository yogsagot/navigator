<!-- source: 2211cbe34092 -->
# Komponenten

Eine Komponente ist eine Widget-Klasse, geschrieben in Markup, in Python oder in beidem. Diese Seite behandelt, wie
die Hälften zusammenpassen, wohin die Dateien gehören und wie man sie baut.

## Die Dateien

`navml/widgets/dialog/label/` enthält eine Komponente mit beiden Hälften:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` liefert die zusammengeführte Klasse. Beim Import wird die generierte
Klasse zur Basisklasse der handgeschriebenen, sodass `label.py` jede Eigenschaft und jedes Kind sieht, das das Markup
deklariert.

Die drei Formen sind für jeden, der die Komponente importiert, austauschbar:

| Form | Beispiel | Wann |
|---|---|---|
| nur Markup | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | sie deklariert und platziert nur Kinder |
| nur Python | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | sie deklariert nichts, was Markup besser ausdrücken würde |
| beides | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | sie hat Kinder *und* zeichnet, oder sie braucht Methoden |

## Die zwei Hälften

Die Markup-Hälfte:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

Die handgeschriebene Hälfte nennt dieselbe Klasse und dieselbe Basisklasse wie das Markup, nie die generierte Klasse:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- Ein handgeschriebenes `__init__` ruft zuerst `super().__init__(**kwargs)` auf; danach existiert jedes Kind mit
  einer `id`.
- Die deklarierten Eigenschaften einer Komponente kommen als Schlüsselwortargumente an:
  `Label(text="~N~ame", link=entry)`. Ein unbekanntes Schlüsselwort löst eine Ausnahme aus.
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) läuft, sobald der ganze Baum existiert,
  einschließlich der Kinder eines abgeleiteten Dokuments. Überschreiben Sie es für Arbeit, die jedes Kind, aber keine
  Anwendung braucht.
- Eine Eigenschaft, die die Ausdrücke des Markups lesen, muss im Markup deklariert sein (`property`), nicht nur in
  Python.

## Verzeichnisse und `__init__.py`

Jede Komponente bekommt ein Verzeichnis, das nach ihrem Modul benannt ist, und die Dateien wiederholen diesen Namen.
Die `__init__.py` des Verzeichnisses exportiert die Klasse weiter:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

Ein Paket von Komponenten registriert sich einmal, in seiner eigenen `__init__.py`, damit sein Markup beim Import
gefunden wird:

```python
import navml

navml.register(__name__)
```

Komponenten sind in Gruppen geordnet (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`).
Die `__init__.py` einer Gruppe enthält einen Docstring und sonst nichts: Der Import einer Komponente darf nicht ihre
Nachbarn importieren, weil der Build eines Dokuments die Komponenten importiert, die es verwendet.

## Bauen

Generieren Sie nach jeder Änderung an einer `.nml` neu. Nennen Sie jedes Paket, das Markup enthält:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` schreibt nichts und endet mit Status 1, wenn eine generierte Datei nicht mehr zu ihrem Markup passt. Der
`.pyi`-Stub übernimmt auch die Methoden und Importe der handgeschriebenen Hälfte; auch eine Änderung an der `.py`
einer Komponente (oder an einem ihrer Mixins) kann ihn also veralten lassen: Bauen Sie auch danach neu.

- Eine generierte Datei beginnt mit `# navml: generated` und wird nur dann überschrieben, wenn sie das tut.
- Bearbeiten Sie `*_nml.py` oder `.pyi` nie von Hand; der nächste Build ersetzt sie.
- Das bloße `python -m navml build` baut nur das installierte Paket `navml`.

Derselbe Build ist auch eine Funktion, [`navml.build.build()`](../../reference/navml/build.md#build). Dies baut eine
Komponente in einem Wegwerf-Paket und verwendet sie:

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

## Von einer Komponente ableiten

Ein Dokument leitet von einer anderen Komponente ab wie von jeder Klasse. Seine eigenen Kinder werden nach denen der
Basisklasse gebaut, und seine Eigenschaftszeilen setzen, was die Basisklasse deklariert:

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

`modal_width: 52` weist eine Eigenschaft zu, aus der die Basisklasse ihre Geometrie bindet. Würde man stattdessen
`width: 52` schreiben, würde das über die Bindung der Basisklasse zuweisen und eine Ausnahme auslösen.

## Komponenten nur in Python

Eine Komponente ohne Markup ist eine gewöhnliche Klasse in einem Komponentenverzeichnis, mit derselben `__init__.py`.
Sie nimmt Schlüsselwortargumente entgegen wie jedes `Widget`:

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

## Eine große Klasse in Mixins aufteilen

Eine handgeschriebene Hälfte, die für eine Datei zu groß ist, wird nach Features in
[`Mixin`](../../reference/navkit/widget.md#mixin)-Module im Komponentenverzeichnis aufgeteilt. Jedes enthält nur
Methoden; Zustand, `keys` und `checks` bleiben in der Klasse.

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

- Die Mixins stehen in den Basisklassen zuerst; die Basisklasse des Markups steht zuletzt.
- Ein Mixin darf weder `keys`, `checks`, `enables` noch irgendein `reactive`/`computed` deklarieren; das wird beim
  Import abgewiesen.
- Jede `on_*`-Methode ist `async def`, in einem Mixin wie überall.
- Hilfsfunktionen, die mehrere Mixins teilen, gehören in ein benachbartes Modul (`helpers.py`), nicht in die `.py`
  der Klasse, was einen Import-Zyklus ergäbe.
- Eine aufgeteilte reine Python-Klasse (ohne `.nml`) bekommt einen generierten `<stem>_surface.pyi`, den ihre Mixins
  unter `TYPE_CHECKING` als `_Base` importieren; `navml build` schreibt ihn.
