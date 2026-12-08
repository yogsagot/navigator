<!-- source: 5d5c54aadec6 -->
# Widget από την Python

Ό,τι κάνει η σήμανση μπορεί να γίνει και σε Python: η σήμανση απλώς παράγει Python. Αυτή η σελίδα δημιουργεί,
αλλάζει, συνδέει, βρίσκει, δίνει εστίαση και αφαιρεί widget μέσα από κώδικα, και κλείνει με τους κανόνες που
δαγκώνουν.

## Δημιουργία

Κάθε [`Widget`](../../reference/navkit/widget.md#widget) δέχεται τη γεωμετρία του και το `parent` ως ορίσματα
λέξεων-κλειδιών. Ένα συστατικό (component) δέχεται επίσης κάθε ιδιότητα που δηλώνει:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

Κάθε παιδί που φτιάχνει η σήμανση ενός συστατικού υπάρχει ήδη μετά τον κατασκευαστή: `dialog.ok`, `dialog.cancel`,
`host.entry`.

## Προσθήκη και τοποθέτηση

Το `parent.add(child)` (ή το `parent=` στον κατασκευαστή) προσαρτά ένα widget. Αν προστεθεί σε widget που είναι ήδη
στην οθόνη, διατάσσεται και προσαρτάται αμέσως.

Ένας απλός γονέας `Widget` διατάσσει τα παιδιά του στο δικό του μέγεθος, εκτός αν μια πλευρά είναι **συνδεδεμένη**.
Για να τοποθετήσετε ένα παιδί μόνοι σας, συνδέστε το:

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
status = Widget(parent=root)
status.pin_rect(0, 23, 80, 1)                 # this rectangle, kept
backdrop = Widget(parent=root)
backdrop.fill_parent()                        # the parent's whole area, following it
sidebar = Widget(parent=root)
sidebar.pin_edges(left=0, top=1, bottom=1)    # insets, as markup's anchors:
sidebar.width = 20
```

Τα παιδιά ενός συστατικού σήμανσης (ενός `Dialog`, ενός `Window`) κρατούν ό,τι τους δίνεται: ένα συστατικό δεν
διατάσσει ποτέ τα παιδιά του.

## Ένα δικό σας widget, χωρίς οθόνη

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.screen import Surface
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Counter(Widget):
    count: int = reactive(0)

    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        self.can_focus = True

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, f"Count: {self.count}", self.style, self.width)

    async def on_key(self, event: KeyEvent) -> bool:
        if event.key == "+":
            self.count += 1          # a reactive write: the widget repaints
            return True
        return False                 # not ours: let it go on


root = Widget()
counter = Counter(parent=root)
counter.pin_rect(2, 1, 20, 1)
terminal = FakeTerminal(40, 5)
app = Application(root, terminal=terminal)

run_app(app, [
    lambda app: counter.focus(),
    KeyEvent(key="+", char="+"),
    KeyEvent(key="+", char="+"),
])
assert counter.count == 2
assert "Count: 0" in terminal.frames[0]
```

- Κάθε χειριστής `on_*` είναι `async def`· ένας σύγχρονος απορρίπτεται όταν δημιουργείται η κλάση.
- Ένας χειριστής επιστρέφει True όταν κατανάλωσε το συμβάν.
- Ένα αντιδραστικό χαρακτηριστικό, όπου κι αν γραφτεί, επανασχεδιάζει ό,τι το διάβασε.

## Αλλαγή ιδιοτήτων

Αναθέστε ένα αντιδραστικό χαρακτηριστικό και ό,τι το διαβάζει ακολουθεί. Δύο πράγματα απορρίπτονται ή χάνονται:

- **Η ανάθεση πάνω από μια ενεργή σύνδεση εγείρει εξαίρεση.** Καλέστε πρώτα `unbind()`.
- **Μια συλλογή πρέπει να αντικατασταθεί, όχι να τροποποιηθεί**, για να μετρήσει ως αλλαγμένη:
  `w.items = [*w.items, "new"]`, ποτέ `w.items.append("new")`.

<!-- test -->
```python
from navkit.reactive import ReactiveError, bind, is_bound, unbind
from navkit.widget import Widget

root = Widget(width=80, height=24)
side = Widget(parent=root)
side.width = bind(lambda w: w.parent.width // 2)     # what markup's `width: parent.width // 2` is
assert side.width == 40
root.width = 100
assert side.width == 50

try:
    side.width = 10
except ReactiveError:
    pass                                             # bound: refused
else:
    raise AssertionError("assigning over a binding should raise")

unbind(side, Widget.width)                           # keep 50, follow nothing
side.width = 10
assert side.width == 10 and not is_bound(side, Widget.width)
```

Η `unbind()` ονομάζει το χαρακτηριστικό με τη δήλωσή του (`Widget.width`, `Label.text`), όχι με συμβολοσειρά.

Μια σύνδεση **που υποχωρεί** (yielding) είναι μια προεπιλογή που μια απλή ανάθεση την αντικαθιστά αντί να
απορρίπτεται. Οι μεταφρασμένες λεζάντες της σήμανσης συνδέονται με αυτόν τον τρόπο, γι' αυτό το
`dialog.ok.text = "~S~ave"` λειτουργεί πάνω από το `text: "O~K~"`:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

Η εμφάνιση ενός widget ορίζεται με `inline_style` ή `merge_style()`· το `style` του είναι υπολογιζόμενη τιμή και δεν
μπορεί να ανατεθεί.

## Τα εφέ ανήκουν στη `mounted()`

Ένα [`effect`](../../reference/navkit/reactive.md#effect) εκτελεί μια συνάρτηση τώρα και ξανά κάθε φορά που αλλάζει
κάτι από όσα διάβασε. Η αφαίρεση ενός widget καταργεί τα εφέ του, οπότε ένα widget που μπορεί να αφαιρεθεί και να
ξαναμπεί (κάθε διάλογος, κάθε παράθυρο) τα δηλώνει στη
[`mounted()`](../../reference/navkit/widget.md#widgetmounted), που εκτελείται σε κάθε προσάρτηση. Απελευθερώστε ό,τι
βρίσκεται έξω από τον αντιδραστικό γράφο (έναν χρονοδιακόπτη, μια διεργασία) στη
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting).

<!-- test -->
```python
from navkit.application import Application
from navkit.reactive import effect, reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, settle


class Watcher(Widget):
    ticks: int = reactive(0)

    def mounted(self) -> None:
        super().mounted()
        self.seen = []
        effect(self, lambda w: w.seen.append(w.ticks))


root = Widget()
app = Application(root, terminal=FakeTerminal(40, 5))
watcher = Watcher(parent=root)        # mounted: the effect runs once
watcher.ticks = 1
settle()                              # what the loop does between events
assert watcher.seen == [0, 1]

root.remove(watcher)                  # its effects are disposed
watcher.ticks = 2
settle()
assert watcher.seen == [0, 1] and not watcher.is_mounted
```

Έξω από βρόχο που εκτελείται, καλέστε `settle()` από το `navigator.testing` ανάμεσα σε μια αλλαγή και στην ανάγνωση
του αποτελέσματος ενός εφέ.

## Εύρεση widget

Δεν υπάρχει γλώσσα ερωτημάτων· το δέντρο είναι απλά χαρακτηριστικά.

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| Για να φτάσετε σε | Χρησιμοποιήστε |
|---|---|
| ένα παιδί της σήμανσης | το `id` του ως χαρακτηριστικό: `dialog.ok`, `field.entry` |
| το δέντρο | `widget.children`, `widget.parent` |
| την εφαρμογή | `widget.application` (None μέχρι την προσάρτηση) |
| ό,τι έχει το πληκτρολόγιο | `app.focused` |
| τον διάλογο ή το μενού στην κορυφή | `app.modal` |
| τα παράθυρα | `desktop.windows()`, `desktop.active_window` |
| τα στοιχεία ελέγχου ενός διαλόγου | `dialog.controls()` |

Το `Widget.name` είναι αυτό που ταιριάζει ένας επιλογέας `#name` σε ένα φύλλο στυλ· δεν είναι id.

## Εστίαση

Η [`focus()`](../../reference/navkit/widget.md#widgetfocus) δίνει σε ένα widget το πληκτρολόγιο και απαντά αν τα
κατάφερε: το widget πρέπει να έχει `can_focus`, να είναι ορατό, όχι απενεργοποιημένο, προσαρτημένο, και μέσα στον
διάλογο της κορυφής αν υπάρχει. Τα `app.focus_next()` και `app.focus_next(reverse=True)` είναι το Tab και το
Shift+Tab.

**Μετακινήστε την εστίαση στην ίδια κλήση που αλλάζει ό,τι εμφανίζεται**, ποτέ από ένα εφέ, που εκτελείται μόνο
μετά από ολόκληρη τη δέσμη συμβάντων:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

Ένας διάλογος ή ένα παράθυρο ορίζει ποιο στοιχείο ελέγχου παίρνει πρώτο το πληκτρολόγιο με το `first_focus`, στη
σήμανση ή ως όρισμα λέξης-κλειδιού.

## Αφαίρεση

Το `parent.remove(child)` αποπροσαρτά το παιδί και ό,τι βρίσκεται κάτω από αυτό, εκτελεί τη `unmounting()` τους,
καταργεί τα εφέ τους και αφαιρεί την εστίαση αν ήταν μέσα του. Το widget μπορεί να προστεθεί ξανά αργότερα.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## Κλείσιμο παραθύρων και διαλόγων

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

Ποτέ μην αφαιρείτε με το χέρι έναν διάλογο ή ένα παράθυρο από τον γονέα του: η `close()` επίσης απαντά σε όποιον
την περιμένει και ενεργοποιεί το επόμενο παράθυρο.

## Εκκίνηση διαλόγων από χειριστές

Ένας χειριστής που περιμένει (await) έναν διάλογο παγώνει το πρόγραμμα: κρατά τον βρόχο που θα σχεδίαζε τον διάλογο
και θα παρέδιδε τα πλήκτρα του. Ξεκινήστε την εργασία με `spawn` και επιστρέψτε:

```python
from navkit.events import KeyEvent
from navkit.widget import Widget
from navml.widgets import Dialog


class Panel(Widget):
    async def on_key(self, event: KeyEvent) -> bool:
        if event.key == "f8":
            self.spawn(self.erase())    # started; the handler returns at once
            return True
        return False

    async def erase(self) -> None:
        answer = await Dialog(title="Erase", prompt="Erase it?", buttons="yes-no").execute(self.application)
        if answer is True:
            ...
```

Το `spawn` χρειάζεται εφαρμογή που εκτελείται· εγείρει εξαίρεση σε widget που δεν είναι προσαρτημένο σε κάποια.
