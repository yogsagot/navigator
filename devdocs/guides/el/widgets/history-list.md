<!-- source: 712ab3f62a2c -->
# HistoryList

Η λίστα των γραμμών που πληκτρολογήθηκαν πριν, που αναπτύσσεται πάνω από μια γραμμή εισαγωγής από το κουμπί `▐↓▌`
δίπλα της: τα `THistory` και `THistoryWindow` του Turbo Vision. Εσείς τοποθετείτε το κουμπί, ένα `History`· η λίστα,
ένα `HistoryList`, είναι αυτό που ανοίγει. Όλα τα κουμπιά που ονομάζουν το ίδιο `history_id` μοιράζονται μία λίστα,
που φυλάσσεται στη βάση δεδομένων από συνεδρία σε συνεδρία.

![Ένας διάλογος «Find» με το ιστορικό του ανεπτυγμένο πάνω από τη γραμμή, με τον δρομέα στη δεύτερη εγγραφή](../../en/widgets/shots/history-list.svg)

## Σε σήμανση

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask what to look for, offering what was looked for before.
FindDialog(Dialog):
    modal_width: 44
    modal_height: 12
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~T~ext to find"
        link: text

    InputLine:
        id: text
        x: 3
        y: 3
        anchors:
            right: 6

    History:
        link: text
        history_id: "find"
        y: 3
        width: 3
        anchors:
            right: 3
```

Το κουμπί μπαίνει αμέσως μετά τη γραμμή του και την ονομάζει με το `link`. Ένα [Field](field.md) είναι λεζάντα,
γραμμή και αυτό το κουμπί σε ένα: σε ένα πεδίο αρκεί το `history_id: "find"`.

## Σε Python

<!-- shot: 48x14 -->
```python
from navml.history import HISTORY
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    for earlier in ("TODO", "def render", "class Widget", "import asyncio"):
        HISTORY.add("find", earlier)          # newest first: "import asyncio" on top
    dialog = Dialog(title="Find", modal_width=44, modal_height=12)
    text = InputLine(parent=dialog, x=3, y=3, width=35, value="on_key")
    Label(parent=dialog, x=2, y=2, width=20, text="~T~ext to find", link=text)
    History(parent=dialog, x=38, y=3, width=3, link=text, history_id="find")
    return dialog
```

Το `HISTORY` είναι η αποθήκη που χρησιμοποιεί κάθε κουμπί: το `add(id, text)` βάζει μια γραμμή στην κορυφή (μια
λίστα κρατά είκοσι, τις νεότερες πρώτες), το `entries(id)` διαβάζει μία πίσω, τα `remove` και `clear` ξεχνούν. Η
λίστα της εικόνας αναπτύχθηκε από το `History.open()`, όπως κάνει το Down μέσα στη γραμμή. Εκείνο κατέγραψε πρώτα το
κείμενο της ίδιας της γραμμής, `on_key`, οπότε η λίστα ανοίγει στη δεύτερη εγγραφή, την προηγούμενη.

Δεν χρειάζεται τίποτα άλλο για να απομνημονευτεί ό,τι πληκτρολογείται: η αποδοχή του διαλόγου καταγράφει κάθε
γραμμή που έχει ιστορικό, και η ακύρωσή του δεν καταγράφει τίποτα. Καλέστε το `button.record()` για να το κάνετε
μόνοι σας.

### Αντί γι' αυτό, μια σταθερή λίστα

Ένα κουμπί στο οποίο δίνονται `choices` αναπτύσσει αυτές αντί για ιστορικό: μια λίστα που παραδίδει το πρόγραμμα,
όπως οι χρήστες στους οποίους μπορεί να δοθεί ένα αρχείο. Δεν καταγράφει τίποτα, ανοίγει στην εγγραφή που ήδη
κρατά η γραμμή, και η πληκτρολόγηση κάνει αναζήτηση σε αυτήν.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## Ιδιότητες

`History`, το κουμπί:

| Ιδιότητα | Προεπιλογή | Τι είναι |
|---|---|---|
| `link` | `None` | Το [InputLine](input-line.md) του οποίου το κείμενο απομνημονεύει και αντικαθιστά. |
| `history_id` | `""` | Ποια λίστα· όλα τα κουμπιά που ονομάζουν το ίδιο id τη μοιράζονται. |
| `choices` | `[]` | Μια σταθερή λίστα προς ανάπτυξη αντί για το ιστορικό, όταν δεν είναι κενή. |

Το `store` είναι το `HistoryStore` που διαβάζει, το `HISTORY` εκτός αν ένα πρόγραμμα παραδώσει άλλο. Το
`HistoryList` που αναπτύσσει είναι ένα [ListViewer](list-viewer.md) μία στήλη πλατύτερο από τη γραμμή σε κάθε
πλευρά και οκτώ γραμμές ψηλό, περικομμένο στα όρια του διαλόγου.

## Συμβάντα και πλήκτρα

| Πλήκτρο | Τι κάνει |
|---|---|
| Down στη γραμμή, ή κλικ στο `▐↓▌` | Καταγράφει τη γραμμή και αναπτύσσει τη λίστα |
| Enter, διπλό κλικ | Βάζει την εγγραφή στη γραμμή, ολόκληρη επιλεγμένη, ώστε η πληκτρολόγηση να την αντικαθιστά |
| Esc | Κλείνει τη λίστα· η γραμμή μένει όπως ήταν |
| Del | Ξεχνά την εγγραφή κάτω από τον δρομέα (μόνο σε ιστορικό) |
| Πληκτρολόγηση | Αναζήτηση σε λίστα `choices`: η πρώτη εγγραφή που αρχίζει έτσι |

## Δείτε επίσης

- [`History` και `HistoryList` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [Η βάση δεδομένων](../12-database.md)
