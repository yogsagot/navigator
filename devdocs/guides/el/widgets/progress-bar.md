<!-- source: 78e589ee2582 -->
# ProgressBar

Μια γραμμή που γεμίζει καθώς γίνεται η δουλειά: `value` από `total`, σχεδιασμένη με τους χαρακτήρες μετρητή του DOS
Navigator, `█` για το μέρος που έγινε και `▒` για το υπόλοιπο. Έχει όσο μήκος λέει όποιος την τοποθετεί· το ποσοστό
ή ένας μετρητής δίπλα της είναι δική σας δουλειά να γραφτεί.

![Ένας διάλογος που αντιγράφει αρχεία, η γραμμή του γεμάτη κατά δύο πέμπτα και 40% από κάτω](../../en/widgets/shots/progress-bar.svg)

## Σε σήμανση

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.progress_bar import ProgressBar

#: How far a copy has got.
CopyProgress(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Copying"
    buttons: "none"

    #: Bytes copied so far, and how many there are.
    property done: 0
    property size: 0

    StaticText:
        y: 2
        anchors:
            left: 2
            right: 2
        text: "readme.txt"

    ProgressBar:
        id: bar
        y: 4
        anchors:
            left: 2
            right: 2
        value: root.done
        total: root.size

    StaticText:
        y: 5
        anchors:
            left: 2
            right: 2
        align: "center"
        text: "%d%%" % bar.percent
```

Συνδέστε τα `value` και `total` με ό,τι μετρά τη δουλειά· η γραμμή επανασχεδιάζεται κάθε φορά που αλλάζει κάποιο από
τα δύο.

## Σε Python

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.progress_bar import ProgressBar


def example() -> Dialog:
    dialog = Dialog(title="Copying", buttons="none", modal_width=40, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=36, text="readme.txt")
    bar = ProgressBar(parent=dialog, x=2, y=4, width=36)
    bar.total = 2_000_000                     # its own values are assigned, not passed
    bar.value = 800_000                       # from the worker's progress, as it goes
    StaticText(parent=dialog, x=2, y=5, width=36, align="center", text=f"{bar.percent}%")
    return dialog
```

Η δουλειά που γίνεται σε ένα νήμα αναφέρει την πρόοδό της σε απλά πεδία· αντιγράψτε τα στο `value` πάνω στον βρόχο
(με ένα χρονόμετρο ή ένα συμβάν που αποστέλλεται), ποτέ από το ίδιο το νήμα.

## Ιδιότητες

| Ιδιότητα | Προεπιλογή | Τι είναι |
|---|---|---|
| `value` | `0` | Πόσο έχει προχωρήσει η δουλειά. |
| `total` | `0` | Μέχρι πού φτάνει. `0` ή λιγότερο σημαίνει δουλειά χωρίς περιεχόμενο, που εμφανίζεται ως ολοκληρωμένη. |
| `fraction` | υπολογιζόμενη | Πόσο έχει γίνει, από 0 έως 1. |
| `percent` | υπολογιζόμενη | Ακέραιο ποσοστό, στρογγυλεμένο προς τα κάτω: 100 μόνο όταν τελειώσει. |

| Ιδιότητα στυλ | Προεπιλογή | Τι είναι |
|---|---|---|
| `chars` | `dos` | Οι χαρακτήρες: `dos` (`█▒`) ή `ascii` (`#.`). |
| τμήμα `::done` | το στυλ του widget | Το μέρος που έγινε, ώστε ένα φύλλο στυλ να το χρωματίζει χωριστά από το υπόλοιπο. |

Το ύψος της είναι εξ ορισμού μία γραμμή. Χωρίς δικό της `tooltip`, όταν το ποντίκι σταθεί πάνω της δείχνει ακριβώς
πόσο έχει γίνει, από πόσο, και πόσο απομένει.

## Δείτε επίσης

- [`ProgressBar` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- [Spinner](spinner.md) για δουλειά της οποίας το τέλος δεν μπορεί να προβλεφθεί
- [Ο βρόχος συμβάντων](../02-event-loop.md) για αναφορά προόδου από ένα νήμα
