# Components

A component is one widget class, written in markup, in Python, or in both. This page covers how the halves fit, where
the files go and how to build them.

## The files

`navml/widgets/dialog/label/` holds a component with both halves:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` gives the merged class. On import, the generated class becomes the
base of the hand-written one, so `label.py` sees every property and child the markup declares.

The three shapes are interchangeable for whoever imports the component:

| Shape | Example | When |
|---|---|---|
| markup only | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | it only declares and places children |
| Python only | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | it declares nothing markup would say better |
| both | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | it has children *and* paints, or needs methods |

## The two halves

The markup half:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

The hand-written half names the same class and the same base as the markup, never the generated class:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- A hand-written `__init__` calls `super().__init__(**kwargs)` first; every child with an `id` exists after it.
- A component's declared properties arrive as keyword arguments: `Label(text="~N~ame", link=entry)`. An unknown
  keyword raises.
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) runs once the whole tree, a derived document's
  children included, exists. Override it for work that needs every child but not an application.
- A property the markup's expressions read must be declared in the markup (`property`), not only in Python.

## Directories and `__init__.py`

Every component gets a directory named after its module, and the files repeat that name. The directory's
`__init__.py` re-exports the class:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

A package of components registers itself once, in its own `__init__.py`, so its markup is found on import:

```python
import navml

navml.register(__name__)
```

Components are grouped (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`). A group's
`__init__.py` holds a docstring and nothing else: importing one component must not import its neighbours, because
building a document imports the components it uses.

## Building

After editing any `.nml`, regenerate. Name every package that holds markup:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` writes nothing and exits 1 when a generated file no longer matches its markup. The `.pyi` stub also copies
the hand-written half's methods and imports, so editing a component's `.py` (or one of its mixins) can make it stale
too: rebuild after that as well.

- A generated file starts with `# navml: generated` and is only ever overwritten if it does.
- Never edit `*_nml.py` or `.pyi` by hand; the next build replaces them.
- The bare `python -m navml build` builds only the installed `navml` package.

The same build is a function, [`navml.build.build()`](../../reference/navml/build.md#build). This builds a component in
a throwaway package and uses it:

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

## Deriving from a component

A document derives from another component like any class. Its own children are built after the base's, and its
property lines set what the base declares:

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

`modal_width: 52` assigns a property the base binds its geometry from. Writing `width: 52` instead would assign over
the base's binding and raise.

## Python-only components

A component with no markup is an ordinary class in a component directory, with the same `__init__.py`. It takes
keyword arguments the way any `Widget` does:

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

## Splitting a big class into mixins

A hand-written half too big for one file is split by feature into [`Mixin`](../../reference/navkit/widget.md#mixin)
modules in the component directory. Each holds methods only; state, `keys` and `checks` stay in the class.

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

- The mixins come first in the bases; the markup's base comes last.
- A mixin may not declare `keys`, `checks`, `enables` or any `reactive`/`computed`; that is refused at import.
- Every `on_*` method is `async def`, in a mixin as anywhere.
- Helpers several mixins share go in a sibling module (`helpers.py`), not in the class's `.py`, which would be an
  import cycle.
- A split Python-only class (no `.nml`) gets a generated `<stem>_surface.pyi` that its mixins import as `_Base`
  under `TYPE_CHECKING`; `navml build` writes it.
