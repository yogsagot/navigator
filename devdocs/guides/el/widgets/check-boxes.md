<!-- source: ab11515117ab -->
# CheckBoxes

Μια στήλη ανεξάρτητων πλαισίων ελέγχου, ναι/όχι: το `TCheckBoxes` του Turbo Vision. Η τιμή του `value` είναι ένας
αριθμός, ένα bit για κάθε στοιχείο, οπότε τρία πλαίσια με επιλεγμένα το πρώτο και το τελευταίο διαβάζονται `0b101`.
Είναι ένα [Cluster](cluster.md), όπως και τα [RadioButtons](radio-buttons.md).

![Τρία πλαίσια ελέγχου σε έναν διάλογο: το πρώτο και το τελευταίο επιλεγμένα, το μεσαίο σε μικτή κατάσταση](../../en/widgets/shots/check-boxes.svg)

## Σε σήμανση

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: How to copy.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Copy"

    CheckBoxes:
        id: options
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"]
        tooltips: ["Keep the files' modes and owners", "", "Read each file back after writing it"]
```

Δώστε τις αρχικές επιλογές από την Python, ως αριθμό: `dialog.options.value = 0b101`.

## Σε Python

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=40, modal_height=10)
    CheckBoxes(parent=dialog, x=2, y=2, width=36, height=3,
               items=["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"],
               value=0b101, mixed=0b010)
    return dialog
```

Διαβάστε το πίσω ανά bit ή ανά λεζάντα:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

Το `mixed` δείχνει ένα πλαίσιο ως `[?]`, ούτε επιλεγμένο ούτε μη επιλεγμένο: ένας διάλογος για πολλά πράγματα που
διαφωνούν μεταξύ τους. Ένα τέτοιο bit είναι μηδέν στο `value`. Ένα πάτημα το κάνει επιλεγμένο· ένα bit στο
`tristate` μπορεί να επιστρέψει ξανά στο `[?]`.

## Ιδιότητες

| Ιδιότητα | Προεπιλογή | Τι είναι |
|---|---|---|
| `items` | `[]` | Οι λεζάντες, η καθεμία με ένα προαιρετικό γράμμα `~A~`. |
| `value` | `0` | Τα επιλεγμένα πλαίσια, το bit *i* για το στοιχείο *i*. |
| `mixed` | `0` | Τα πλαίσια που εμφανίζονται ως `[?]`. |
| `tristate` | `0` | Τα πλαίσια που ένα πάτημα μπορεί να επαναφέρει στο `[?]`. |
| `sel` | `0` | Το στοιχείο όπου βρίσκεται το πληκτρολόγιο· η μετακίνησή του δεν επιλέγει τίποτα. |
| `enable_mask` | `-1` | Τα στοιχεία που μπορούν να αλλάξουν, ένα bit το καθένα· ένα μηδενικό bit κάνει το στοιχείο γκρι. |
| `tooltips` | `[]` | Η συμβουλή κάθε στοιχείου, σε αντιστοιχία με τα `items`. |
| `checked` | | Οι επιλεγμένες λεζάντες χωρίς τα σημάδια `~` (μόνο για ανάγνωση). |

Όσες γραμμές δεν χωρούν στο `height` συνεχίζουν σε άλλη στήλη. Τα σημάδια ακολουθούν το `--marks` της εφαρμογής
(`[X]`, `[■]`...) ή την ιδιότητα στυλ `look`.

## Πλήκτρα

| Πλήκτρο | Τι κάνει |
|---|---|
| Up, Down, Home, End | Μετακίνηση ανάμεσα στα στοιχεία |
| Left, Right | Η επόμενη στήλη, όταν υπάρχουν περισσότερες |
| Space | Επιλογή ή αποεπιλογή του στοιχείου |
| Alt+γράμμα, γράμμα | Επιλογή ή αποεπιλογή του στοιχείου που σημειώνει η λεζάντα του |

Ένα κλικ επιλέγει ή αποεπιλέγει το στοιχείο κάτω από τον δείκτη.

## Δείτε επίσης

- [`CheckBoxes` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [Διάλογοι και στοιχεία ελέγχου](../09-dialogs-and-controls.md)
