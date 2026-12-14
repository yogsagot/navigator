<!-- source: b45439e2b546 -->
# Spinner

Ένα κελί που περιστρέφεται όσο συνεχίζεται μια εργασία: για εργασία της οποίας το τέλος δεν μπορεί να προβλεφθεί, ώστε
ένα πλαίσιο που γράφει *Ανάγνωση αρχείου* να μη μοιάζει με κολλημένο πρόγραμμα. Προχωρά μόνο του, κάθε `interval`
χιλιοστά του δευτερολέπτου, όσο βρίσκεται στην οθόνη.

![Ένα πλαίσιο που διαβάζει ένα αρχείο, με έναν δείκτη δραστηριότητας να περιστρέφεται δίπλα στο μήνυμά του](../../en/widgets/shots/spinner.svg)

## Σε σήμανση

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.spinner import Spinner

#: Work of unknown length.
ReadingBox(Dialog):
    modal_width: 34
    modal_height: 5
    title: ""
    buttons: "none"

    Spinner:
        id: spinner
        x: 9
        y: 2
        width: 1
        height: 1

    StaticText:
        x: 11
        y: 2
        width: 20
        text: "Reading file"
```

## Σε Python

<!-- shot: 40x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.spinner import Spinner


def example() -> Dialog:
    dialog = Dialog(title="", buttons="none", modal_width=34, modal_height=5)
    Spinner(parent=dialog, x=9, y=2, width=1, height=1)
    StaticText(parent=dialog, x=11, y=2, width=20, text="Reading file")
    return dialog
```

Αρχίζει να περιστρέφεται όταν προσαρτάται και σταματά όταν αφαιρείται: δεν υπάρχει τίποτα να ξεκινήσετε ή να
σταματήσετε με το χέρι. Ορίστε το `interval` σε `0` για να το ακινητοποιήσετε, ή κρύψτε το (`visible`) μόλις
τελειώσει η εργασία.

## Ιδιότητες

| Ιδιότητα | Προεπιλογή | Τι είναι |
|---|---|---|
| `interval` | `100` | Χιλιοστά του δευτερολέπτου ανάμεσα στα καρέ· `0` ή λιγότερο το ακινητοποιεί. |
| `frame` | `0` | Ποιο καρέ εμφανίζεται· μετρά προς τα πάνω επ' άπειρον, και το κελί το δείχνει modulo το μήκος του συνόλου. |

| Ιδιότητα στυλ | Προεπιλογή | Τι είναι |
|---|---|---|
| `frames` | `auto` | Οι χαρακτήρες από τους οποίους περνά: `auto` και `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) ή `ascii`. |

Οι δικές του τιμές ανατίθενται μετά την κατασκευή (`spinner.interval = 0`), δεν δίνονται ως λέξεις-κλειδιά.

## Δείτε επίσης

- [`Spinner` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md) για εργασία της οποίας το μήκος είναι γνωστό
- [Timer](timer.md), που τρέχει στο ίδιο ρολόι
