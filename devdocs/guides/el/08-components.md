<!-- source: 2211cbe34092 -->
# Συστατικά

Ένα συστατικό (component) είναι μία κλάση widget, γραμμένη σε σήμανση, σε Python ή και στα δύο. Αυτή η σελίδα εξηγεί πώς ταιριάζουν τα δύο μισά, πού μπαίνουν τα αρχεία και πώς μεταγλωττίζονται.

## Τα αρχεία

Το `navml/widgets/dialog/label/` περιέχει ένα συστατικό με τα δύο μισά:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

Το `from navml.widgets.dialog.label import Label` δίνει τη συγχωνευμένη κλάση. Κατά την εισαγωγή, η παραγόμενη κλάση γίνεται βάση της γραμμένης με το χέρι, οπότε το `label.py` βλέπει κάθε ιδιότητα και θυγατρικό που δηλώνει η σήμανση.

Οι τρεις μορφές είναι εναλλάξιμες για όποιον εισάγει το συστατικό:

| Μορφή | Παράδειγμα | Πότε |
|---|---|---|
| μόνο σήμανση | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | μόνο δηλώνει και τοποθετεί θυγατρικά |
| μόνο Python | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | δεν δηλώνει τίποτα που η σήμανση θα έλεγε καλύτερα |
| και τα δύο | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | έχει θυγατρικά *και* σχεδιάζει, ή χρειάζεται μεθόδους |

## Τα δύο μισά

Το μισό σε σήμανση:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

Το μισό γραμμένο με το χέρι ονομάζει την ίδια κλάση και την ίδια βάση με τη σήμανση, ποτέ την παραγόμενη κλάση:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- Ένα `__init__` γραμμένο με το χέρι καλεί πρώτα το `super().__init__(**kwargs)`· μετά από αυτό υπάρχει κάθε θυγατρικό με `id`.
- Οι δηλωμένες ιδιότητες ενός συστατικού φτάνουν ως ορίσματα με όνομα: `Label(text="~N~ame", link=entry)`. Ένα άγνωστο όρισμα εγείρει εξαίρεση.
- Το [`Component.built()`](../../reference/navml/component.md#componentbuilt) εκτελείται μόλις υπάρξει ολόκληρο το δέντρο, μαζί με τα θυγατρικά ενός παράγωγου εγγράφου. Υπερκαλύψτε το για εργασία που χρειάζεται όλα τα θυγατρικά αλλά όχι εφαρμογή.
- Μια ιδιότητα που διαβάζουν οι εκφράσεις της σήμανσης πρέπει να δηλώνεται στη σήμανση (`property`), όχι μόνο στην Python.

## Κατάλογοι και `__init__.py`

Κάθε συστατικό παίρνει έναν κατάλογο με το όνομα του αρθρώματός του, και τα αρχεία επαναλαμβάνουν αυτό το όνομα. Το `__init__.py` του καταλόγου επανεξάγει την κλάση:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

Ένα πακέτο συστατικών καταχωρίζεται μία φορά, στο δικό του `__init__.py`, ώστε η σήμανσή του να βρίσκεται κατά την εισαγωγή:

```python
import navml

navml.register(__name__)
```

Τα συστατικά ομαδοποιούνται (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`). Το `__init__.py` μιας ομάδας περιέχει ένα docstring και τίποτε άλλο: η εισαγωγή ενός συστατικού δεν πρέπει να εισάγει τους γείτονές του, επειδή η μεταγλώττιση ενός εγγράφου εισάγει τα συστατικά που χρησιμοποιεί.

## Μεταγλώττιση

Μετά από κάθε επεξεργασία ενός `.nml`, παραγάγετε ξανά τον κώδικα. Ονομάστε κάθε πακέτο που περιέχει σήμανση:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

Το `--check` δεν γράφει τίποτα και τερματίζει με 1 όταν ένα παραγόμενο αρχείο δεν ταιριάζει πια με τη σήμανσή του. Το στέλεχος `.pyi` αντιγράφει επίσης τις μεθόδους και τις εισαγωγές του μισού γραμμένου με το χέρι, οπότε η επεξεργασία του `.py` ενός συστατικού (ή ενός από τα mixin του) μπορεί κι αυτή να το κάνει παρωχημένο: μεταγλωττίστε ξανά και μετά από αυτό.

- Ένα παραγόμενο αρχείο αρχίζει με `# navml: generated` και αντικαθίσταται μόνο αν αρχίζει έτσι.
- Ποτέ μην επεξεργάζεστε με το χέρι τα `*_nml.py` ή `.pyi`· η επόμενη μεταγλώττιση τα αντικαθιστά.
- Το σκέτο `python -m navml build` μεταγλωττίζει μόνο το εγκατεστημένο πακέτο `navml`.

Η ίδια μεταγλώττιση είναι και συνάρτηση, η [`navml.build.build()`](../../reference/navml/build.md#build). Το παρακάτω μεταγλωττίζει ένα συστατικό σε ένα πακέτο μιας χρήσης και το χρησιμοποιεί:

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

## Παραγωγή από συστατικό

Ένα έγγραφο παράγεται από άλλο συστατικό όπως από οποιαδήποτε κλάση. Τα δικά του θυγατρικά κατασκευάζονται μετά από εκείνα της βάσης, και οι γραμμές ιδιοτήτων του ορίζουν ό,τι δηλώνει η βάση:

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

Το `modal_width: 52` αναθέτει μια ιδιότητα από την οποία η βάση συνδέει τη γεωμετρία της. Αν γράφατε `width: 52`, η ανάθεση θα γινόταν πάνω στη σύνδεση της βάσης και θα εγειρόταν εξαίρεση.

## Συστατικά μόνο σε Python

Ένα συστατικό χωρίς σήμανση είναι μια συνηθισμένη κλάση σε κατάλογο συστατικού, με το ίδιο `__init__.py`. Δέχεται ορίσματα με όνομα όπως κάθε `Widget`:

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

## Διάσπαση μεγάλης κλάσης σε mixin

Ένα μισό γραμμένο με το χέρι, πολύ μεγάλο για ένα αρχείο, διασπάται ανά λειτουργία σε αρθρώματα [`Mixin`](../../reference/navkit/widget.md#mixin) μέσα στον κατάλογο του συστατικού. Το καθένα περιέχει μόνο μεθόδους· η κατάσταση, τα `keys` και τα `checks` μένουν στην κλάση.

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

- Τα mixin μπαίνουν πρώτα στις βάσεις· η βάση της σήμανσης μπαίνει τελευταία.
- Ένα mixin δεν μπορεί να δηλώνει `keys`, `checks`, `enables` ή κάποιο `reactive`/`computed`· αυτό απορρίπτεται κατά την εισαγωγή.
- Κάθε μέθοδος `on_*` είναι `async def`, σε mixin όπως και παντού αλλού.
- Οι βοηθητικές συναρτήσεις που μοιράζονται πολλά mixin μπαίνουν σε ένα γειτονικό άρθρωμα (`helpers.py`), όχι στο `.py` της κλάσης, γιατί αυτό θα ήταν κυκλική εισαγωγή.
- Μια κλάση μόνο σε Python που έχει διασπαστεί (χωρίς `.nml`) παίρνει ένα παραγόμενο `<stem>_surface.pyi`, το οποίο τα mixin της εισάγουν ως `_Base` υπό `TYPE_CHECKING`· το γράφει το `navml build`.
