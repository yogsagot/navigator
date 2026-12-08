<!-- source: 720aa5a61f92 -->
# Συμβάντα, εντολές και πλήκτρα

Η είσοδος κατεβαίνει προς το widget που έχει την εστίαση· τα συμβάντα ενός widget ανεβαίνουν από αυτό προς τα πάνω. Μια εντολή είναι ένα συμβάν που ζητά ο χρήστης, με πλήκτρο, μενού ή κουμπί, όπου κι αν βρίσκεται το πληκτρολόγιο.

## Τα συμβάντα και οι χειριστές τους

Ένα [`Event`](../../reference/navkit/events.md#event) είναι μια αμετάβλητη (frozen) dataclass. Το όνομα του χειριστή του προκύπτει από το όνομα της κλάσης: αφαιρέστε το `Event`, γράψτε το υπόλοιπο σε snake_case και προσθέστε μπροστά το `on_`.

| Συμβάν | Χειριστής |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (δικό σας) | `on_click` |
| `MakeDirectory` (εντολή) | `on_make_directory` |

Κάθε χειριστής είναι `async def` και επιστρέφει `True` όταν έχει χειριστεί το συμβάν.

## Δικά σας συμβάντα

Δηλώστε το συμβάν, απαριθμήστε το στο `emits` του widget και στείλτε το με [`emit()`](../../reference/navkit/widget.md#widgetemit). Το συμβάν πηγαίνει στο ίδιο το widget, έπειτα σε κάθε πρόγονό του, έπειτα στην εφαρμογή, και σταματά στον πρώτο χειριστή που επιστρέφει `True`.

```python
from dataclasses import dataclass

from navkit.events import Event


@dataclass(frozen=True, slots=True)
class PickedEvent(Event):  # handled by on_picked
    name: str
```

<!-- test -->
```python
from navkit.application import Application
from navkit.events import Event, KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class PickedEvent(Event):  # no fields, so no @dataclass needed
    pass


class Chooser(Widget):
    emits = (PickedEvent,)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True

    async def on_key(self, event):
        if event.matches("enter"):
            await self.emit(PickedEvent())
            return True
        return False


class Window(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.picked = 0
        self.chooser = self.add(Chooser())

    async def on_picked(self, event):
        self.picked += 1
        return True


window = Window()
app = Application(window, terminal=FakeTerminal())
window.chooser.focus()
run_app(app, [KeyEvent("enter")])
assert window.picked == 1
```

Η σήμανση συνδέει ένα συμβάν ενός θυγατρικού widget με μια μέθοδο μέσω του id του: `on_<id>_<event>` (δείτε [Η γλώσσα `.nml`](07-nml-syntax.md)).

## Εντολές

Μια [`Command`](../../reference/navkit/commands.md#command) είναι ένα συμβάν με `title` για τα μενού και τη γραμμή πλήκτρων. Στέλνεται από το widget που έχει την εστίαση προς τα έξω, οπότε **την εκτελεί το πλησιέστερο widget που έχει τον χειριστή**, όποιος κι αν αντιστοίχισε το πλήκτρο.

```python
from dataclasses import dataclass

from navkit.commands import Command


class MakeDirectory(Command):
    title = "Make directory"
    key_title = "MkDir"  # shorter, for the key bar


@dataclass(frozen=True, slots=True)
class GoTo(Command):  # a command with fields is a dataclass
    title = "Go to"
    line: int = 0
```

## Πίνακες πλήκτρων

Το `keys` ενός widget αντιστοιχίζει περιγραφές πλήκτρων σε εντολές. Όταν ένα πλήκτρο φτάνει σε widget της διαδρομής εστίασης, ο πίνακάς του εξετάζεται πριν από το `on_key` του. Οι πίνακες συγχωνεύονται κατά μήκος της ιεραρχίας κλάσεων, και υπερισχύει η αντιστοίχιση της υποκλάσης.

<!-- test -->
```python
from navkit.application import Application
from navkit.commands import Command
from navkit.events import KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Save(Command):
    title = "Save"


class Editor(Widget):
    keys = {"ctrl+s": Save, "f2": Save}

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True
        self.saved = 0
        self.modified = False

    def refusal(self, command):
        if isinstance(command, Save) and not self.modified:
            return "Nothing to save"
        return ""

    async def on_save(self, command):
        self.saved += 1
        self.modified = False
        return True

    async def on_key(self, event):
        if event.is_printable:
            self.modified = True
            return True
        return False


editor = Editor()
app = Application(editor, terminal=FakeTerminal())
editor.focus()
run_app(app, [KeyEvent("f2"), KeyEvent("a", "a"), KeyEvent("s", ctrl=True)])
assert editor.saved == 1  # the first F2 found Save disabled, so the key fell through
assert not app.command_enabled(Save)
```

- **Οι περιγραφές πλήκτρων** γράφονται με πεζά, με τους τροποποιητές στη σειρά `ctrl+alt+shift+super`· το διάστημα είναι `space`, το `+` είναι `plus`. Ένας συνδυασμός διαδοχικών πλήκτρων (chord) είναι πλήκτρα χωρισμένα με κενό: `"ctrl+k b"`. Μια περιγραφή που δεν μπορεί να ταιριάξει με κανένα πλήκτρο απορρίπτεται όταν δημιουργείται η κλάση.
- **Μια εντολή που δεν τη χειρίζεται κανείς είναι απενεργοποιημένη**, και το πλήκτρο μιας απενεργοποιημένης εντολής περνά παρακάτω σαν να μην είχε αντιστοίχιση.
- **Αποφασίζει ο πλησιέστερος χειριστής.** Υπερκαλύψτε το [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal) για να πείτε γιατί όχι (ένα γκριζαρισμένο στοιχείο μενού ή της γραμμής πλήκτρων το δείχνει ως αναδυόμενη συμβουλή)· το [`enables()`](../../reference/navkit/widget.md#widgetenables) είναι `not refusal(...)`.
- Το [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) επιστρέφει `True`/`False` για έναν διακόπτη, που ένα μενού τον δείχνει με σημάδι επιλογής· `None` για οτιδήποτε άλλο.
- Διαβάζετε αυτές τις τιμές από αντιδραστική κατάσταση: τα μενού και η γραμμή πλήκτρων τις ρωτούν σε κάθε καρέ.

Στη σήμανση ο πίνακας είναι ένα μπλοκ `keys:` στη ρίζα:

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## Ο πίνακας της εφαρμογής

Το `Application.keys` εξετάζεται πριν από κάθε widget, για πλήκτρα που πρέπει να λειτουργούν παντού, και **παραμερίζει όσο είναι ανοιχτό ένα αποκλειστικό (modal) παράθυρο**. Το ίδιο το `on_key` της εφαρμογής βλέπει ένα πλήκτρο μετά από αυτόν τον πίνακα και πριν από τα widget.

```python
from navkit.application import Application
from navkit.commands import Command


class Quit(Command):
    title = "Quit"


class MyApp(Application):
    keys = {"alt+x": Quit, "f10": OpenMenu}

    async def on_quit(self, command):
        self.exit()
        return True
```

## Εκτέλεση εντολής από κώδικα

Το [`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) ζητά μια εντολή σαν να είχε πατηθεί το πλήκτρο της· τα στοιχεία μενού και τα κουμπιά της γραμμής πλήκτρων το καλούν. Τα [`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) και [`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) απαντούν σε ό,τι χρειάζεται να δείξει ένα μενού.

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## Η γραμμή πλήκτρων

Η γραμμή πλήκτρων του Navigator διαβάζεται από τις αντιστοιχίσεις: το [`app.bindings()`](../../reference/navkit/app/input.md#inputbindings) είναι κάθε πλήκτρο που ζητά μια εντολή από εκεί όπου βρίσκεται τώρα το πληκτρολόγιο, πρώτα τα πλησιέστερα. Το [`key_label()`](../../reference/navkit/commands.md#key_label) γράφει ένα πλήκτρο για προβολή, και το [`key_for()`](../../reference/navkit/commands.md#key_for) βρίσκει το πλήκτρο που εκτελεί μια εντολή.

<!-- test -->
```python
from navkit.application import Application
from navkit.commands import Command, key_for, key_label
from navkit.widget import Widget


class View(Command):
    title = "View"


class Edit(Command):
    title = "Edit"


class Files(Widget):
    keys = {"f3": View, "f4": Edit}

    async def on_view(self, command):
        return True


files = Files()
app = Application(files)
files.can_focus = True
files.focus()
assert {key: type(command) for key, command in app.bindings().items()} == {"f3": View, "f4": Edit}
assert app.command_enabled(View) and not app.command_enabled(Edit)  # nobody handles Edit
assert key_label(key_for(app, View)) == "F3"
```

Έτσι μια γραμμή πλήκτρων δείχνει το *F3 View* κανονικά και το *F4 Edit* γκριζαρισμένο. Τα πλήκτρα που ένα widget δέχεται χωρίς πίνακα (το Space μιας λίστας, τα βέλη μιας λειτουργίας) τα προσφέρει στη γραμμή πλήκτρων το [`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) ως ζεύγη `(label, caption)`. Κάθε υπόδειξη πλήκτρου ανήκει στη γραμμή πλήκτρων, ποτέ στο περίγραμμα ενός παραθύρου.
