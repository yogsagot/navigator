<!-- source: 2211cbe34092 -->
# Componentes

Un componente es una clase de widget, escrita en marcado, en Python o en ambos. Esta página explica cómo encajan las
mitades, dónde van los archivos y cómo se compilan.

## Los archivos

`navml/widgets/dialog/label/` contiene un componente con ambas mitades:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` da la clase combinada. Al importarla, la clase generada pasa a ser la
base de la escrita a mano, así que `label.py` ve todas las propiedades y todos los hijos que declara el marcado.

Las tres formas son intercambiables para quien importa el componente:

| Forma | Ejemplo | Cuándo |
|---|---|---|
| solo marcado | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | solo declara y coloca hijos |
| solo Python | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | no declara nada que el marcado diría mejor |
| ambos | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | tiene hijos *y* pinta, o necesita métodos |

## Las dos mitades

La mitad de marcado:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

La mitad escrita a mano nombra la misma clase y la misma base que el marcado, nunca la clase generada:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- Un `__init__` escrito a mano llama primero a `super().__init__(**kwargs)`; después de esa llamada existen todos los
  hijos con `id`.
- Las propiedades declaradas de un componente llegan como argumentos con nombre: `Label(text="~N~ame", link=entry)`.
  Un argumento desconocido lanza una excepción.
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) se ejecuta cuando existe todo el árbol,
  incluidos los hijos de un documento derivado. Redefínalo para el trabajo que necesita todos los hijos pero no una
  aplicación.
- Una propiedad que leen las expresiones del marcado debe declararse en el marcado (`property`), no solo en Python.

## Directorios y `__init__.py`

Cada componente tiene un directorio con el nombre de su módulo, y los archivos repiten ese nombre. El `__init__.py`
del directorio vuelve a exportar la clase:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

Un paquete de componentes se registra una vez, en su propio `__init__.py`, para que su marcado se encuentre al
importarlo:

```python
import navml

navml.register(__name__)
```

Los componentes se agrupan (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`). El
`__init__.py` de un grupo contiene una docstring y nada más: importar un componente no debe importar a sus vecinos,
porque compilar un documento importa los componentes que usa.

## Compilación

Después de editar cualquier `.nml`, regenere. Nombre todos los paquetes que contienen marcado:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` no escribe nada y termina con 1 cuando un archivo generado ya no coincide con su marcado. El stub `.pyi`
copia también los métodos y las importaciones de la mitad escrita a mano, así que editar el `.py` de un componente (o
uno de sus mixins) también puede dejarlo desactualizado: vuelva a compilar también después de eso.

- Un archivo generado empieza por `# navml: generated` y solo se sobrescribe si empieza así.
- Nunca edite `*_nml.py` ni `.pyi` a mano; la siguiente compilación los sustituye.
- `python -m navml build` sin más compila solo el paquete `navml` instalado.

La misma compilación es una función, [`navml.build.build()`](../../reference/navml/build.md#build). Esto compila un
componente en un paquete desechable y lo usa:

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

## Derivar de un componente

Un documento deriva de otro componente como de cualquier clase. Sus propios hijos se construyen después de los de la
base, y sus líneas de propiedad asignan lo que declara la base:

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

`modal_width: 52` asigna una propiedad de la que la base enlaza su geometría. Escribir `width: 52` en su lugar
asignaría sobre el enlace de la base y lanzaría una excepción.

## Componentes solo en Python

Un componente sin marcado es una clase normal en un directorio de componente, con el mismo `__init__.py`. Acepta
argumentos con nombre como cualquier `Widget`:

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

## Dividir una clase grande en mixins

Una mitad escrita a mano demasiado grande para un solo archivo se divide por funcionalidades en módulos
[`Mixin`](../../reference/navkit/widget.md#mixin) (clases de mezcla) dentro del directorio del componente. Cada uno
contiene solo métodos; el estado, `keys` y `checks` se quedan en la clase.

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

- Los mixins van primero entre las bases; la base del marcado va la última.
- Un mixin no puede declarar `keys`, `checks`, `enables` ni ningún `reactive`/`computed`; eso se rechaza al importar.
- Todo método `on_*` es `async def`, en un mixin como en cualquier otro sitio.
- Las funciones auxiliares que comparten varios mixins van en un módulo hermano (`helpers.py`), no en el `.py` de la
  clase, lo que sería una importación circular.
- Una clase solo en Python dividida (sin `.nml`) recibe un `<stem>_surface.pyi` generado que sus mixins importan como
  `_Base` bajo `TYPE_CHECKING`; lo escribe `navml build`.
