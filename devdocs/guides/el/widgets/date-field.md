<!-- source: 9a294b3f4fbf -->
# DateField

Μια λεζάντα, μια γραμμή που κρατά μια ημερομηνία και το κουμπί `▐↓▌` που αναπτύσσει ένα ημερολόγιο για να
επιλέξετε από αυτό: ένα [Field](field.md) του οποίου το κουμπί ιστορικού είναι ένα [DateButton](date-button.md). Η
γραμμή είναι ένα [MaskedLine](masked-line.md) με ψηφία στις θέσεις που τους δίνει το `date_format`.

![Ένα πεδίο ημερομηνίας με την τιμή 15-03-2026 σε έναν διάλογο](../../en/widgets/shots/date-field.svg)

## Σε σήμανση

```nml
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog

#: Ask when a task is due.
DueDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Due date"

    DateField:
        id: due
        x: 2
        y: 2
        width: 26
        height: 1
        label_text: "~D~ue on"
        label_width: 10
        date_format: "%d-%m-%Y"
```

Σε αντίθεση με ένα [Field](field.md), ένα `DateField` δεν έχει δικό του ύψος: γράψτε `height: 1`. Το `value` είναι
το κείμενο της γραμμής, γραμμένο όπως το ορίζει το `date_format`. Δώστε του αρχική τιμή από την Python
(`dialog.due.value = "15-03-2026"`) και διαβάστε το πίσω με τον ίδιο τρόπο· το
`datetime.datetime.strptime(value, format)` το μετατρέπει σε ημερομηνία.

## Σε Python

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Due date", modal_width=40, modal_height=8)
    due = DateField(parent=dialog, x=2, y=2, width=26, height=1, label_text="~D~ue on", label_width=10,
                    date_format="%d-%m-%Y")
    due.value = "15-03-2026"    # an alias of the line's value: set once the field is built
    return dialog
```

## Ιδιότητες

| Ιδιότητα | Προεπιλογή | Τι είναι |
|---|---|---|
| `label_text` | `""` | Η λεζάντα, με ένα τμήμα `~A~`. |
| `label_width` | `12` | Πόσες στήλες πιάνει η λεζάντα πριν αρχίσει η γραμμή. |
| `date_format` | `"%d-%m-%Y"` | Πώς γράφει η γραμμή μια ημερομηνία, με τις οδηγίες του `strftime`. |
| `value` | `""` | Το κείμενο στη γραμμή (ψευδώνυμο του `value` του `MaskedLine` της). |

Τα παιδιά του έχουν id: `caption` (το [Label](label.md)), `entry` (το [MaskedLine](masked-line.md)) και `picker`
(το [DateButton](date-button.md)).

## Πλήκτρα

| Πλήκτρο | Τι κάνει |
|---|---|
| ψηφία | Πληκτρολογούνται πάνω στις θέσεις που τους δίνει η μορφή |
| Up, Down | Αλλάζουν την ημερομηνία κατά τη θέση κάτω από τον δρομέα κειμένου: μία ή δέκα ημέρες, ένας ή δέκα μήνες, από ένα έως χίλια έτη |
| Alt+Down | Αναπτύσσει το ημερολόγιο |
| Alt+γράμμα | Το σημειωμένο γράμμα της λεζάντας δίνει εστίαση στη γραμμή |

Το βήμα μεταφέρεται όπως σε ένα ημερολόγιο: `31-10-2026` και μία ημέρα κάνει `01-11-2026`.

## Δείτε επίσης

- [`DateField` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Διάλογοι και στοιχεία ελέγχου](../09-dialogs-and-controls.md)
