<!-- source: 42c4982f6bf9 -->
# Field

Μια λεζάντα και η γραμμή που ονομάζει, η μία δίπλα στην άλλη, με ένα προαιρετικό κουμπί `▐↓▌` που αναπτύσσει τις
γραμμές που πληκτρολογήθηκαν πριν: ένα [Label](label.md), ένα [InputLine](input-line.md) και ένα κουμπί
[History](history-list.md) σε μια σειρά. Ο τρόπος με τον οποίο οι περισσότεροι διάλογοι ζητούν μία γραμμή κειμένου.

![Δύο πεδία σε έναν διάλογο, το πρώτο με κουμπί ιστορικού](../../en/widgets/shots/field.svg)

## Σε σήμανση

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Connect to a server.
ConnectDialog(Dialog):
    modal_width: 50
    modal_height: 11
    title: "Connect"

    Field:
        id: host
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~H~ost"
        label_width: 8
        history_id: "connect_host"

    Field:
        id: user
        y: 4
        anchors:
            left: 2
            right: 2
        label_text: "~U~ser"
        label_width: 8
```

Ένα πεδίο έχει ύψος μίας γραμμής· μη γράφετε `height: 1`. Οι γραμμές που πληκτρολογούνται σε πεδία με το ίδιο
`history_id` προσφέρονται από όλα αυτά· το OK καταγράφει τη γραμμή, το κουμπί *Ακύρωση* όχι.

## Σε Python

<!-- shot: 56x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Connect", modal_width=50, modal_height=11)
    host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8,
                 history_id="connect_host")
    host.value = "example.org"
    user = Field(parent=dialog, x=2, y=4, width=46, label_text="~U~ser", label_width=8)
    user.choices = ["root", "juris"]          # a fixed list instead of a history
    return dialog
```

Το `value` φτάνει στη γραμμή μέσα του (`field.entry.value`) και προς τις δύο κατευθύνσεις· διαβάστε το από το
`accept()`.

## Ιδιότητες

| Ιδιότητα | Προεπιλογή | Τι είναι |
|---|---|---|
| `value` | `""` | Το κείμενο στη γραμμή (ψευδώνυμο του `entry.value`). |
| `label_text` | `""` | Η λεζάντα, με ένα τμήμα `~A~`. |
| `label_width` | `12` | Οι στήλες που πιάνει η λεζάντα πριν αρχίσει η γραμμή. |
| `history_id` | `""` | Το ιστορικό στο οποίο η γραμμή απομνημονεύει· αν οριστεί, εμφανίζεται το κουμπί `▐↓▌`, που πιάνει τρεις στήλες. |
| `choices` | `[]` | Μια σταθερή λίστα που αναπτύσσει το κουμπί αντί για ιστορικό. |
| `key` | `""` | Τι επεξεργάζεται το πεδίο, κατά όνομα, για μια σελίδα που δίνει αρχικές τιμές στα πεδία της και τα συλλέγει. |

Τα μέρη του έχουν id: `caption` (το `Label`), `entry` (το `InputLine`) και `history` (το κουμπί).

## Πλήκτρα

| Πλήκτρο | Τι κάνει |
|---|---|
| Alt+γράμμα | Βάζει το πληκτρολόγιο στη γραμμή· το γράμμα είναι αυτό που σημειώνει η λεζάντα |
| Down | Αναπτύσσει το ιστορικό ή τις επιλογές |

Κάθε άλλο πλήκτρο ανήκει στο [InputLine](input-line.md).

## Δείτε επίσης

- [`Field` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [Διάλογοι και στοιχεία ελέγχου](../09-dialogs-and-controls.md)
