<!-- source: 9c2100ae9b4a -->
# Tooltip

Το πλαίσιο στο οποίο εμφανίζεται το `tooltip` ενός widget: το navkit εμφανίζει ένα δίπλα στον δείκτη όταν το ποντίκι
σταθεί πάνω σε ένα widget που έχει αναδυόμενη συμβουλή (tooltip), και το απομακρύνει με την επόμενη είσοδο. Το
Shift+F11 δείχνει τη συμβουλή του σημείου όπου βρίσκεται το πληκτρολόγιο, για τερματικό που δεν αναφέρει δείκτη σε
αναμονή και για όποιον δεν πιάνει το ποντίκι. Εσείς δίνετε το κείμενο· η εφαρμογή φτιάχνει το πλαίσιο.

![Ένας διάλογος με την εστίαση στο δεύτερο πλαίσιο ελέγχου και τη συμβουλή του από κάτω](../../en/widgets/shots/tooltip.svg)

## Σε σήμανση

Το `tooltip` είναι ιδιότητα κάθε widget, οπότε είναι μία γραμμή όπου κι αν δηλώνεται το widget:

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: Copy's options, each explained by a tooltip.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 9
    title: "Copy"
    buttons: "ok"

    CheckBoxes:
        x: 3
        y: 2
        width: 34
        height: 2
        items: ["~K~eep dates", "Copy ~a~ccess rights"]
        tooltips: ["The copy gets the original's times", "Owner, group and mode as the original's"]
        tooltip: "How the copies are made"
```

Ένα cluster παίρνει μία συμβουλή ανά στοιχείο (`tooltips`)· ένα στοιχείο χωρίς δική του δείχνει το `tooltip` του
ίδιου του cluster. Ένα widget χωρίς συμβουλή δείχνει ό,τι λέει ο πλησιέστερος πρόγονος που έχει.

## Σε Python

<!-- shot: 60x11 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="ok", modal_width=40, modal_height=9)
    options = CheckBoxes(parent=dialog, x=3, y=2, width=34, height=2,
                         items=["~K~eep dates", "Copy ~a~ccess rights"])
    options.tooltips = ["The copy gets the original's times", "Owner, group and mode as the original's"]
    options.tooltip = "How the copies are made"
    return dialog
```

Η εικόνα δείχνει το Shift+F11 πατημένο στο δεύτερο πλαίσιο ελέγχου: το `app.show_focus_tooltip()` κάνει το ίδιο από
τον κώδικα. Ένα widget που σχεδιάζει πολλά πράγματα απαντά ανάλογα με τη θέση, παρακάμπτοντας το `tooltip_at(x, y)`,
και λέει πού βρίσκεται το πληκτρολόγιο ανάμεσά τους με το `tooltip_anchor()`:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## Πλήκτρα σε συμβουλή

Μια απλή συμβολοσειρά εμφανίζεται όπως είναι, μαζί με τα `~`, οπότε μια διαδρομή δεν χρειάζεται
ποτέ διαφυγή χαρακτήρων. Για να ξεχωρίσετε ένα πλήκτρο με το χρώμα `key` της συμβουλής, φτιάξτε το κείμενο με το
`with_keys`, που το κάνει `Markup`:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## Ιδιότητες

| Σε κάθε widget | Τι είναι |
|---|---|
| `tooltip` | Αυτό που δείχνει το ποντίκι όταν σταθεί πάνω του· `""` για καμία. |
| `tooltip_passes` | Αν, χωρίς δική του, αφήνει τους προγόνους του να απαντήσουν. `False` στη γραμμή κύλισης μιας λίστας. |
| `tooltip_at(x, y)` | Η συμβουλή σε ένα σημείο στις δικές του συντεταγμένες: το `tooltip`, εκτός αν παρακαμφθεί. |
| `tooltip_anchor()` | Πού βρίσκεται το πληκτρολόγιο μέσα του, για το Shift+F11: ο δρομέας κειμένου, αλλιώς η γωνία. |

| Στην εφαρμογή | Τι είναι |
|---|---|
| `tooltip_delay` | Τα χιλιοστά του δευτερολέπτου που μένει ακίνητος ο δείκτης πριν εμφανιστεί το πλαίσιο. |
| `show_focus_tooltip()` | Δείχνει τώρα τη συμβουλή του πληκτρολογίου· `False` όπου δεν υπάρχει. |

Το ίδιο το widget `Tooltip` έχει `text` (μία γραμμή ανά `\n`) και `anchor`, το κελί του δείκτη. Τοποθετείται ένα
κελί κάτω και δεξιά από το anchor, ή αριστερά ή πάνω από αυτό όπου θα ξεπερνούσε το άκρο, και αναδιπλώνει γραμμές
πλατύτερες από την οθόνη. Το τμήμα του `::key` χρωματίζει τα πλήκτρα που ονομάζονται σε `Markup`.

## Δείτε επίσης

- [`Tooltip` στην αναφορά βιβλιοθήκης](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md), ένα πλαίσιο που φεύγει μόνο του
- [Widget](widget.md), όπου δηλώνεται το `tooltip`
