<!-- source: a743ccc0260b -->
# Modal

Ένα σταθερό, κεντραρισμένο πλαίσιο με περίγραμμα που κρατά όλη την είσοδο μέχρι να κλείσει: το περίγραμμα, ο τίτλος
και το εικονίδιο κλεισίματος που έχει κάθε [Dialog](dialog.md), χωρίς τα κουμπιά και την απάντηση. Χρησιμοποιήστε το
για ένα πλαίσιο που δείχνει κάτι και το κατεβάζει ο κώδικας, όπως ένα «παρακαλώ περιμένετε»· χρησιμοποιήστε ένα
`Dialog` για οτιδήποτε ρωτά.

![Ένα αποκλειστικό πλαίσιο που λέει ότι διαβάζει έναν κατάλογο](../../en/widgets/shots/modal.svg)

## Σε σήμανση

```nml
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText

#: Shown while a long read runs; taken down by code.
WaitBox(Modal):
    modal_width: 40
    modal_height: 6
    title: "Please wait"
    closable: False

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Reading /usr/share..."
```

Το μέγεθος είναι συνδεδεμένο με τα `modal_width` και `modal_height`, και το πλαίσιο κεντράρεται: ορίστε αυτά, ποτέ τα
`width` και `height`, αλλιώς το πλαίσιο τεντώνεται σε όλη την οθόνη όταν εμφανιστεί.

## Σε Python

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

Ένα αποκλειστικό (modal) πλαίσιο δεν έχει `execute()`: εμφανίστε το με το `overlay()` της εφαρμογής και κατεβάστε το με
το `close()`. Πλήκτρα και κλικ έξω από αυτό δεν φτάνουν πουθενά όσο είναι ανοιχτό, και η εστίαση επιστρέφει εκεί όπου
ήταν όταν κλείσει.

```python
from navkit.widget import Widget
from navml.widgets.dialog.modal import Modal


class Reader(Widget):
    async def on_read(self, event) -> bool:
        self.wait = self.application.overlay(Modal(title="Please wait", modal_width=40, modal_height=6))
        self.spawn(self._read())
        return True

    async def _read(self) -> None:
        ...                      # the long work, on a thread
        self.wait.close()        # take the box down
```

## Ιδιότητες

| Ιδιότητα | Προεπιλογή | Τι είναι |
|---|---|---|
| `title` | `""` | Κεντραρισμένος στην πάνω άκρη, με ένα κενό από κάθε πλευρά. |
| `modal_width`, `modal_height` | `50`, `10` | Το μέγεθος που ζητά· κεντράρεται. |
| `closable` | `True` | Αν σχεδιάζεται η γωνία `[■]` και αν ένα κλικ πάνω της κλείνει το πλαίσιο. |
| `first_focus` | `None` | Το στοιχείο ελέγχου στο οποίο πηγαίνει πρώτα το πληκτρολόγιο, αλλιώς το πρώτο στη σειρά του Tab. |
| `help_topic` | `""` | Τι δείχνει το F1 όσο το πληκτρολόγιο βρίσκεται εδώ. |

Ιδιότητες στυλ: `border` (`double` από προεπιλογή) και τα τμήματα `::title` και `::icon`. Ένα αποκλειστικό πλαίσιο
ρίχνει σκιά.

## Πλήκτρα

| Πλήκτρο | Τι κάνει |
|---|---|
| Alt+γράμμα | Ενεργοποιεί το στοιχείο ελέγχου του οποίου η λεζάντα σημειώνει αυτό το γράμμα με `~` |

Τα Tab και Esc ανήκουν σε ένα [Dialog](dialog.md)· ένα σκέτο αποκλειστικό πλαίσιο τα αφήνει στα στοιχεία ελέγχου του.

## Δείτε επίσης

- [`Modal` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [Διάλογοι και στοιχεία ελέγχου](../09-dialogs-and-controls.md)
