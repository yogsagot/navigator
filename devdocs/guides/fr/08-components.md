<!-- source: 2211cbe34092 -->
# Composants

Un composant est une classe de widget, écrite en balisage, en Python, ou dans les deux. Cette page explique comment
les moitiés s'assemblent, où vont les fichiers et comment les construire.

## Les fichiers

`navml/widgets/dialog/label/` contient un composant à deux moitiés :

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` donne la classe fusionnée. À l'import, la classe générée devient la
base de la classe écrite à la main, si bien que `label.py` voit toutes les propriétés et tous les enfants que le
balisage déclare.

Les trois formes sont interchangeables pour qui importe le composant :

| Forme | Exemple | Quand |
|---|---|---|
| balisage seul | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | il ne fait que déclarer et placer des enfants |
| Python seul | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | il ne déclare rien que le balisage dirait mieux |
| les deux | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | il a des enfants *et* dessine, ou a besoin de méthodes |

## Les deux moitiés

La moitié balisage :

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

La moitié écrite à la main nomme la même classe et la même base que le balisage, jamais la classe générée :

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- Un `__init__` écrit à la main appelle d'abord `super().__init__(**kwargs)` ; tout enfant doté d'un `id` existe
  après cet appel.
- Les propriétés déclarées d'un composant arrivent sous forme d'arguments nommés : `Label(text="~N~ame", link=entry)`.
  Un argument nommé inconnu lève une exception.
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) s'exécute une fois que tout l'arbre existe,
  y compris les enfants d'un document dérivé. Redéfinissez-la pour un travail qui a besoin de tous les enfants mais
  pas d'une application.
- Une propriété que lisent les expressions du balisage doit être déclarée dans le balisage (`property`), et pas
  seulement en Python.

## Répertoires et `__init__.py`

Chaque composant a un répertoire nommé d'après son module, et les fichiers reprennent ce nom. Le `__init__.py` du
répertoire réexporte la classe :

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

Un paquet de composants s'enregistre une fois, dans son propre `__init__.py`, pour que son balisage soit trouvé à
l'import :

```python
import navml

navml.register(__name__)
```

Les composants sont regroupés (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`). Le
`__init__.py` d'un groupe contient une docstring et rien d'autre : importer un composant ne doit pas importer ses
voisins, car construire un document importe les composants qu'il utilise.

## Le build

Après toute modification d'un `.nml`, régénérez. Nommez chaque paquet qui contient du balisage :

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` n'écrit rien et sort avec le code 1 lorsqu'un fichier généré ne correspond plus à son balisage. Le stub
`.pyi` recopie aussi les méthodes et les imports de la moitié écrite à la main ; modifier le `.py` d'un composant (ou
l'un de ses mixins) peut donc aussi le rendre périmé : reconstruisez également après cela.

- Un fichier généré commence par `# navml: generated` et n'est jamais écrasé que s'il commence ainsi.
- Ne modifiez jamais `*_nml.py` ni `.pyi` à la main ; le build suivant les remplace.
- Le simple `python -m navml build` ne construit que le paquet `navml` installé.

Le même build existe sous forme de fonction, [`navml.build.build()`](../../reference/navml/build.md#build). Ceci
construit un composant dans un paquet jetable et l'utilise :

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

## Dériver d'un composant

Un document dérive d'un autre composant comme de n'importe quelle classe. Ses propres enfants sont construits après
ceux de la base, et ses lignes de propriété affectent ce que la base déclare :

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

`modal_width: 52` affecte une propriété dont la base lie sa géométrie. Écrire `width: 52` à la place affecterait une
valeur par-dessus la liaison de la base et lèverait une exception.

## Composants en Python seul

Un composant sans balisage est une classe ordinaire dans un répertoire de composant, avec le même `__init__.py`. Il
prend des arguments nommés comme n'importe quel `Widget` :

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

## Découper une grosse classe en mixins

Une moitié écrite à la main trop grosse pour un seul fichier est découpée par fonctionnalité en modules
[`Mixin`](../../reference/navkit/widget.md#mixin) dans le répertoire du composant. Chacun ne contient que des
méthodes ; l'état, `keys` et `checks` restent dans la classe.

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

- Les mixins viennent en premier dans les bases ; la base du balisage vient en dernier.
- Un mixin ne peut déclarer ni `keys`, ni `checks`, ni `enables`, ni aucun `reactive`/`computed` ; c'est refusé à
  l'import.
- Toute méthode `on_*` est `async def`, dans un mixin comme partout ailleurs.
- Les fonctions utilitaires que plusieurs mixins partagent vont dans un module voisin (`helpers.py`), pas dans le
  `.py` de la classe, ce qui créerait un import circulaire.
- Une classe en Python seul découpée (sans `.nml`) reçoit un `<stem>_surface.pyi` généré, que ses mixins importent
  sous le nom `_Base` sous `TYPE_CHECKING` ; `navml build` l'écrit.
