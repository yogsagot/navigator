<!-- source: bb334b16b18d -->
# Control

Η βάση για καθετί στο οποίο ένας διάλογος μπορεί να δώσει το πληκτρολόγιο: η εστιάσιμη προβολή του Turbo Vision. Ένα
`Control` είναι ένα [Widget](widget.md) που παίρνει την εστίαση εκτός αν είναι απενεργοποιημένο, αποκρίνεται στο
γράμμα `~X~` του και δέχεται τις δηλωμένες ιδιότητές του ως ορίσματα-λέξεις-κλειδιά του κατασκευαστή. Φτιάξτε μια
υποκλάση του για ένα στοιχείο ελέγχου που η βιβλιοθήκη δεν έχει.

![Ένας διάλογος με έναν μετρητή ποσότητας, χτισμένο πάνω στο Control, και ένα κουμπί OK](../../en/widgets/shots/control.svg)

## Σε σήμανση

Το μισό σήμανσης ενός στοιχείου ελέγχου δηλώνει τι κρατά· το πώς σχεδιάζεται και τι κάνουν τα πλήκτρα ανήκει στο
μισό γραμμένο με το χέρι (`stepper.py` δίπλα στο `stepper.nml`):

```nml
from navml.widgets.dialog.control import Control

#: A number changed with the arrows, between two bounds.
Stepper(Control):
    class default_height: 1

    #: The caption, with its ~letter~.
    property text: ""
    property value: 1
    property minimum: 0
    property maximum: 99
```

Τοποθετημένο σε έναν διάλογο, είναι όπως κάθε στοιχείο ελέγχου: `Stepper:` με `text: "~Q~uantity"`, `value: 3`, και η
σειρά Tab του διαλόγου, το γράμμα του και το `disabled` λειτουργούν αμέσως.

## Σε Python

<!-- shot: 40x10 -->
```python
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.screen import Surface
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.control import Control
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import draw_caption


class Stepper(Control):
    """A number changed with the arrows, between two bounds."""

    text: str = reactive("")
    value: int = reactive(1)
    minimum: int = reactive(0)
    maximum: int = reactive(99)

    parts = ("shortcut", "value")
    default_height = 1

    def render(self, surface: Surface) -> None:
        surface.fill(0, 0, self.width, self.height, " ", self.style)
        used = draw_caption(surface, 0, 0, self.text, self.style, self.part_style("shortcut"))
        surface.draw_text(used + 1, 0, f" ◄ {self.value:>2} ► ", self.part_style("value"))

    async def on_key(self, event: KeyEvent) -> bool:
        if self.inert:
            return False
        if event.key in ("left", "-"):
            self.value = max(self.minimum, self.value - 1)
        elif event.key in ("right", "plus"):
            self.value = min(self.maximum, self.value + 1)
        else:
            return False
        return True


def example() -> Dialog:
    dialog = Dialog(title="Order", buttons="none", modal_width=34, modal_height=8)
    Stepper(parent=dialog, x=3, y=2, width=24, text="~Q~uantity", value=3, maximum=10)
    Button("~O~K", parent=dialog, x=11, y=4, width=10, height=2, default=True)
    return dialog
```

Το `take_declared` είναι αυτό που κάνει το `Stepper(value=3)` να λειτουργεί: κάθε αντιδραστική τιμή που δηλώνει η
κλάση είναι λέξη-κλειδί. Το πρώτο στοιχείο ελέγχου του διαλόγου παίρνει το πληκτρολόγιο, γι' αυτό η εικόνα δείχνει τον μετρητή
εστιασμένο.

Ένα φύλλο στυλ το μορφοποιεί με το όνομα της κλάσης του, τα τμήματα και τις καταστάσεις του (οι μεταβλητές του ίδιου του
θέματος το κρατούν στην όψη του διαλόγου):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## Τι προσθέτει στο Widget

| Όνομα | Τι είναι |
|---|---|
| `accepts_focus` | Χαρακτηριστικό κλάσης: αν θα έπαιρνε το πληκτρολόγιο όταν είναι ενεργό. `False` για ένα [Label](label.md). |
| `disabled` | Το βγάζει από τη σειρά Tab και το γκριζάρει· το `inert` είναι αληθές όσο αυτό ή κάποιος πρόγονός του είναι απενεργοποιημένος. |
| `can_focus` | Συνδεδεμένο με `accepts_focus and not inert`: διαβάστε το, μην του αναθέτετε τιμή. |
| `key` | Τι επεξεργάζεται, με όνομα, για μια σελίδα που δίνει αρχικές τιμές στα στοιχεία ελέγχου της και τα συλλέγει μέσω αυτού. |
| `shortcut` | Υπολογιζόμενο: το `~letter~` του `text` του, με πεζά, ή `""`. |
| `shortcut_match(letter)` | Αν το γράμμα το φτάνει αυτή τη στιγμή. |
| `activate(letter)` | Τι κάνει το γράμμα: εστίαση, εκτός αν μια υποκλάση ορίζει κάτι παραπάνω (ένα κουμπί πατιέται). |
| `on_mouse_click` | Εστιάζει με πάτημα του αριστερού κουμπιού και δεν διεκδικεί τίποτα: καλέστε το πρώτο από μια παράκαμψη. |

Το `parse_shortcut("~O~K")` δίνει `("OK", 0, "o")`· τα `shortcut_runs` και `draw_caption` σχεδιάζουν μια λεζάντα με
το γράμμα της τονισμένο σε μία κλήση.

## Δείτε επίσης

- [`Control` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md), το στοιχείο ελέγχου πίσω από τα πλαίσια ελέγχου και τα κουμπιά επιλογής
- [Widget](widget.md), και [Διάλογοι και στοιχεία ελέγχου](../09-dialogs-and-controls.md)
