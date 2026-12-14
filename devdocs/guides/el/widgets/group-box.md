<!-- source: 9e5d10a7bc22 -->
# GroupBox

Ένα μονό περίγραμμα με τίτλο γύρω από σχετικά στοιχεία ελέγχου, όπως σχεδίαζε τα πλαίσιά του το *Πληροφορίες
συστήματος* του DOS Navigator: η προβολή με περίγραμμα του Turbo Vision, με μια ετικέτα στην πάνω γραμμή της. Δεν
παίρνει ποτέ το πληκτρολόγιο· το παίρνουν τα στοιχεία ελέγχου μέσα του.

![Ένα πλαίσιο ομάδας με τίτλο Options γύρω από δύο πλαίσια ελέγχου](../../en/widgets/shots/group-box.svg)

## Σε σήμανση

Τα παιδιά τοποθετούνται στις συντεταγμένες του ίδιου του πλαισίου· το περίγραμμα παίρνει την εξωτερική γραμμή και
στήλη σε κάθε πλευρά, οπότε το πρώτο ελεύθερο κελί είναι `x: 1`, `y: 1`.

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.group_box import GroupBox

#: Choose how to search.
SearchDialog(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Search"

    GroupBox:
        x: 2
        y: 2
        height: 4
        anchors:
            right: 2
        title: "~O~ptions"

        CheckBoxes:
            id: options
            x: 1
            y: 1
            height: 2
            anchors:
                right: 1
            items: ["~C~ase sensitive", "~W~hole words"]
```

## Σε Python

<!-- shot: 44x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.group_box import GroupBox


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=40, modal_height=10)
    box = GroupBox(parent=dialog, x=2, y=2, width=36, height=4, title="~O~ptions")
    CheckBoxes(parent=box, x=1, y=1, width=34, height=2, items=["~C~ase sensitive", "~W~hole words"])
    return dialog
```

## Ιδιότητες

| Ιδιότητα | Προεπιλογή | Τι είναι |
|---|---|---|
| `title` | `""` | Η λεζάντα στο πάνω άκρο, δύο κελιά προς τα μέσα, με ένα κενό σε κάθε πλευρά· ένα τμήμα `~A~` σχεδιάζεται στο χρώμα συντόμευσης. Κενή: χωρίς λεζάντα. |

| Ιδιότητα στυλ | Προεπιλογή | Τι είναι |
|---|---|---|
| `border` | `single` | Οι χαρακτήρες του περιγράμματος: ένα από τα σύνολα χαρακτήρων πλαισίου (`single`, `double`...). |

Τα τμήματά του είναι τα `title` και `shortcut`, ώστε ένα φύλλο στυλ να χρωματίζει τη λεζάντα και το σημειωμένο
γράμμα της.

## Δείτε επίσης

- [`GroupBox` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [Φύλλα στυλ](../06-stylesheets.md)
