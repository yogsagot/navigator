<!-- source: c05477d6bb32 -->
# Button

Ένα πλαίσιο που πατιέται, με κεντραρισμένη λεζάντα και σκιά από μισά μπλοκ: το `TButton` του Turbo Vision όπως το
σχεδιάζει ο DOS Navigator. Τα `►` και `◄` σημειώνουν το κουμπί που θα πατούσε το Enter. Όταν πατηθεί, ζητά την
`command` του ή εκπέμπει ένα κλικ.

![Ένας διάλογος με κουμπί Browse δίπλα σε ένα πεδίο, πάνω από τα OK και Cancel](../../en/widgets/shots/button.svg)

## Σε σήμανση

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Pick a directory to copy into.
TargetDialog(Dialog):
    modal_width: 50
    modal_height: 10
    title: "Copy"

    Field:
        id: target
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~T~o"
        label_width: 4

    Button:
        id: browse
        x: 2
        y: 4
        width: 14
        height: 2
        text: "~B~rowse..."
        on_click: root.close("browse")
```

Ένα κουμπί έχει ύψος δύο γραμμών (την όψη του και τη σκιά του) και είναι μία στήλη φαρδύτερο από την όψη του. Το
`on_click:` είναι χειριστής μίας γραμμής· χωρίς γραμμή, ένα κλικ σε παιδί με `id` φτάνει στο μισό σε Python ως
`on_<id>_click`:

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## Σε Python

<!-- shot: 56x12 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=50, modal_height=10)
    target = Field(parent=dialog, x=2, y=2, width=46, label_text="~T~o", label_width=4)
    target.value = "/srv/backup/"
    Button("~B~rowse...", parent=dialog, x=2, y=4, width=14, height=2)
    return dialog
```

Ένα κουμπί που εκτελεί μια εντολή αντί να εκπέμπει κλικ τη δέχεται ως `command=`: μια κλάση ή ένα στιγμιότυπο εντολής,
που ζητείται όπως θα τη ζητούσε ένα πλήκτρο ή ένα στοιχείο μενού.

## Ιδιότητες

| Ιδιότητα | Προεπιλογή | Τι είναι |
|---|---|---|
| `text` | `""` | Η λεζάντα, με ένα τμήμα `~A~` που σημειώνει το γράμμα που το πατά. |
| `default` | `False` | Αν το Enter πατά αυτό το κουμπί από οπουδήποτε στον διάλογο. Ένα ανά διάλογο. |
| `command` | `None` | Μια κλάση ή ένα στιγμιότυπο εντολής που ζητείται όταν πατηθεί· το `None` εκπέμπει αντί γι' αυτό ένα κλικ. |
| `flat` | `False` | Σχεδιάζεται χωρίς σκιά, με την όψη να γεμίζει το ορθογώνιο: ένα μικρό κουμπί μίας γραμμής δίπλα σε μια γραμμή. |
| `down` | `False` | Αν σχεδιάζεται πατημένο: όσο το κρατά το ποντίκι ή το Space. |

## Συμβάντα και πλήκτρα

| Συμβάν | Πότε |
|---|---|
| `ClickEvent` (`on_click`) | Όταν πατηθεί με Enter, Space, το Alt+γράμμα του ή κλικ, και δεν έχει `command` |

| Πλήκτρο | Τι κάνει |
|---|---|
| Enter, Space | Το πατά· το Space κάνει κλικ όταν αφεθεί |
| Alt+γράμμα | Παίρνει το πληκτρολόγιο και το πατά, από οπουδήποτε στον διάλογο |
| Left, Up, Right, Down | Το πληκτρολόγιο στο γειτονικό κουμπί της σειράς |

Το κλικ έρχεται όταν το κουμπί του ποντικιού αφεθεί πάνω του. Η συμβουλή του ονομάζει τα πλήκτρα που το πατούν.

## Δείτε επίσης

- [`Button` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [Διάλογοι και στοιχεία ελέγχου](../09-dialogs-and-controls.md), [Συμβάντα, εντολές και πλήκτρα](../05-events-commands-keys.md)
