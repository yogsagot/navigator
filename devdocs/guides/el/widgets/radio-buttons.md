<!-- source: 6d035ea79436 -->
# RadioButtons

Μια στήλη επιλογών από τις οποίες επιλέγεται ακριβώς μία: το `TRadioButtons` του Turbo Vision. Το `value` του είναι ο
δείκτης της επιλεγμένης. Είναι ένα [Cluster](cluster.md), όπως και τα [CheckBoxes](check-boxes.md).

![Τρία κουμπιά επιλογής σε έναν διάλογο, με επιλεγμένο το δεύτερο](../../en/widgets/shots/radio-buttons.svg)

## Σε σήμανση

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

#: How to sort.
SortDialog(Dialog):
    modal_width: 36
    modal_height: 10
    title: "Sort"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~S~ort by"
        link: order

    RadioButtons:
        id: order
        x: 13
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["~N~ame", "Si~z~e", "~D~ate"]
```

## Σε Python

<!-- shot: 42x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons


def example() -> Dialog:
    dialog = Dialog(title="Sort", modal_width=36, modal_height=10)
    order = RadioButtons(parent=dialog, x=13, y=2, width=21, height=3,
                         items=["~N~ame", "Si~z~e", "~D~ate"], value=1)
    Label(parent=dialog, x=2, y=2, width=10, text="~S~ort by", link=order)
    return dialog
```

Διαβάστε την απάντηση ως δείκτη ή ως τη λεζάντα του:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## Ιδιότητες

| Ιδιότητα | Προεπιλογή | Τι είναι |
|---|---|---|
| `items` | `[]` | Οι λεζάντες, η καθεμία με προαιρετικό γράμμα `~A~`. |
| `value` | `0` | Ο δείκτης του επιλεγμένου στοιχείου. |
| `sel` | `0` | Το στοιχείο όπου βρίσκεται το πληκτρολόγιο· εδώ η μετακίνησή του επιλέγει και το στοιχείο. |
| `enable_mask` | `-1` | Τα στοιχεία που μπορούν να επιλεγούν, ένα bit το καθένα· ένα μηδενισμένο bit γκριζάρει το στοιχείο. |
| `tooltips` | `[]` | Η συμβουλή κάθε στοιχείου, σε αντιστοιχία με τα `items`. |
| `choice` | | Η επιλεγμένη λεζάντα, χωρίς το σημάδι `~` (μόνο για ανάγνωση). |

Γραμμές περισσότερες από όσες χωρά το `height` συνεχίζουν σε άλλη στήλη.

## Πλήκτρα

| Πλήκτρο | Τι κάνει |
|---|---|
| Up, Down, Home, End | Κίνηση, και επιλογή του στοιχείου όπου φτάνει |
| Left, Right | Η επόμενη στήλη, όταν υπάρχουν περισσότερες |
| Space | Επιλέγει το στοιχείο |
| Alt+γράμμα, γράμμα | Επιλέγει το στοιχείο του οποίου η λεζάντα το σημειώνει |

Ένα κλικ επιλέγει το στοιχείο κάτω από τον δείκτη του ποντικιού.

## Δείτε επίσης

- [`RadioButtons` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [Διάλογοι και στοιχεία ελέγχου](../09-dialogs-and-controls.md)
