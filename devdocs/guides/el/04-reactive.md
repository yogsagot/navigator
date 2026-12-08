<!-- source: 6222934c4d1d -->
# Αντιδραστικές τιμές

Ένα αντιδραστικό χαρακτηριστικό μοιάζει με απλό χαρακτηριστικό, αλλά θυμάται ποιος το διάβασε. Αλλάξτε το, και ό,τι
προκύπτει από αυτό παύει να είναι ενημερωμένο· τα widget που το σχεδίασαν επανασχεδιάζονται. Όλα αυτά βρίσκονται
στο [`navkit.reactive`](../../reference/navkit/reactive.md).

| Δήλωση | Τι είναι |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | μια πηγή: μια τιμή που αναθέτετε εσείς |
| [`computed`](../../reference/navkit/reactive.md#computed) | μια τιμή που προκύπτει από άλλες, και υπολογίζεται ξανά όταν διαβαστεί αφού αυτές αλλάξουν |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | ένα αντιδραστικό χαρακτηριστικό *ενός στιγμιότυπου* που ακολουθεί μια έκφραση |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | μια παρενέργεια που εκτελείται ξανά αφού αλλάξουν οι είσοδοί της |

## `reactive` και `computed`

<!-- test -->
```python
from navkit.reactive import computed, reactive


class Selection:
    names: tuple[str, ...] = reactive(())
    cursor: int = reactive(0)

    @computed
    def current(self) -> str | None:
        return self.names[self.cursor] if self.names else None


selection = Selection()
selection.names = ("a.txt", "b.txt")
selection.cursor = 1
assert selection.current == "b.txt"  # recomputed on read, once
```

Οποιοδήποτε αντικείμενο με `__dict__` μπορεί να τα φέρει· σε ένα [`Widget`](../../reference/navkit/widget.md#widget),
μια αλλαγή σε οποιοδήποτε αντιδραστικό χαρακτηριστικό ζητά επανασχεδίαση. Μια μεταβλητή προεπιλεγμένη τιμή δίνεται με
`factory=`: `entries: list = reactive(factory=list)`.

**Κάθε εγγραφή ελέγχεται με βάση την επισήμανση τύπου.** Το `count: int = reactive(0)` απορρίπτει ένα `str` με
[`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (ένα `TypeError`). Δηλώστε τύπο `Any`, ή
κανέναν τύπο, για να παρακάμψετε τον έλεγχο.

## Οι συλλογές πρέπει να αντικαθίστανται

Μια αλλαγή γίνεται αντιληπτή όταν στο χαρακτηριστικό ανατίθεται μια *διαφορετική* τιμή. Αν τροποποιήσετε μια λίστα
επί τόπου και την αναθέσετε ξανά, δεν αλλάζει τίποτα.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## Μια υπολογιζόμενη τιμή δεν μπορεί να γράφει

Μια υπολογιζόμενη τιμή (computed) είναι καθαρή: μπορεί να εκτελεστεί ξανά οποιαδήποτε στιγμή, ακόμη και στη μέση
μιας σχεδίασης. Η ανάθεση τιμής σε αντιδραστικό χαρακτηριστικό μέσα από αυτήν εγείρει
[`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror). Γι' αυτό χρησιμοποιήστε ένα εφέ.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## Συνδέσεις

Το `obj.attr = bind(lambda obj: ...)` κάνει το χαρακτηριστικό ενός στιγμιότυπου να ακολουθεί μια έκφραση. Η έκφραση
παίρνει το αντικείμενο στο οποίο ανήκει το χαρακτηριστικό· εκτελείται οκνηρά και ξανά μόνο όταν έχει αλλάξει κάτι
που διάβασε. Σε αυτό μεταγλωττίζονται οι εκφράσεις ιδιοτήτων της σήμανσης.

<!-- test -->
```python
from navkit.reactive import ReactiveError, bind, is_bound, reactive, unbind
from navkit.widget import Widget

parent = Widget(width=80, height=25)
child = parent.add(Widget())
child.width = bind(lambda w: w.parent.width // 2)
assert child.width == 40
parent.width = 100
assert child.width == 50

try:
    child.width = 10  # assigning over a live binding raises
except ReactiveError:
    pass

unbind(child, Widget.width)  # keeps the last value; now assignable again
child.width = 10
assert not is_bound(child, Widget.width)
```

- **Η ανάθεση τιμής πάνω σε ενεργή σύνδεση εγείρει εξαίρεση.** Πρώτα `unbind()`, ή αναθέστε ένα άλλο `bind()` για
  να την αντικαταστήσετε.
- Οι [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound)
  και [`peek()`](../../reference/navkit/reactive.md#peek) κατονομάζουν το χαρακτηριστικό μέσω του χαρακτηριστικού της
  κλάσης (`Widget.width`), όχι με συμβολοσειρά.
- Ένα `bind()` σε χαρακτηριστικό που δεν είναι αντιδραστικό απλώς αποθηκεύεται: τίποτα δεν ακολουθεί. Το repr του,
  `<unassigned binding ...>`, το προδίδει.
- Μια ιδιότητα widget στην οποία πλοηγείται το ίδιο το widget, όπως το `path` ενός πλαισίου, δεν μπορεί να συνδεθεί:
  της ανατίθεται τιμή καθώς κινείται ο χρήστης. Δώστε της αντί γι' αυτό μια αρχική τιμή.

## Εφέ

Ένα εφέ (effect) εκτελείται μία φορά αμέσως (έτσι μαθαίνει τι διαβάζει) και ξανά αφού αλλάξει οποιαδήποτε από αυτές
τις τιμές. Εκτελείται **μετά τη δέσμη συμβάντων, πριν από τη σχεδίαση**, ποτέ στη μέση ενός χειριστή. Μπορεί να
αναθέτει τιμές, να διαβάζει τον δίσκο μέσω νήματος ή οτιδήποτε άλλο.

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import effect, reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Viewer(Widget):
    path: str = reactive("")
    title: str = reactive("")

    def mounted(self):
        # In mounted(), not __init__: remove() disposes a widget's effects.
        effect(self, Viewer._retitle)

    def _retitle(self):
        self.title = f"View: {self.path or 'nothing'}"

    async def on_key(self, event):
        self.path = "/etc/hosts"
        return True


viewer = Viewer()
run_app(Application(viewer, terminal=FakeTerminal()), [KeyEvent("enter")])
assert viewer.title == "View: /etc/hosts"
```

**Τα εφέ ανήκουν στη `mounted()`** για κάθε widget που μπορεί να αφαιρεθεί και να μπει ξανά:
η [`remove()`](../../reference/navkit/widget.md#widgetremove) καταργεί τα εφέ ολόκληρου του υποδέντρου, και ένα
widget που μπαίνει ξανά προσαρτάται ξανά. Η `effect()` επιστρέφει ένα αντικείμενο του οποίου η `dispose()` το
σταματά νωρίτερα.

Χρησιμοποιήστε την [`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek) για να διαβάσετε μια τιμή μέσα
σε εφέ χωρίς να εξαρτηθεί το εφέ από αυτήν, συνήθως το χαρακτηριστικό στο οποίο το εφέ πρόκειται να αναθέσει τιμή.

## Δοκιμές χωρίς εφαρμογή

Όταν δεν εκτελείται βρόχος, τίποτα δεν εκτελεί τα εφέ που περιμένουν στην ουρά. Ένα τεστ που αλλάζει ένα μοντέλο
απευθείας καλεί τη [`settle()`](../../reference/navigator/testing.md#settle) πριν από τους ελέγχους.

<!-- test -->
```python
from navkit.reactive import effect, reactive
from navigator.testing import settle


class Model:
    query: str = reactive("")


model = Model()
searches = []
effect(model, lambda m: searches.append(m.query))
model.query = "*.py"
assert searches == [""]  # queued, not run
settle()
assert searches == ["", "*.py"]
```
