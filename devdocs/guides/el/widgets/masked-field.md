<!-- source: 36b89890519f -->
# MaskedField

Μια λεζάντα και ένα [MaskedLine](masked-line.md) το ένα δίπλα στο άλλο: ψηφία σε σταθερές θέσεις, και τίποτε άλλο.
Το σχήμα του [Field](field.md), χωρίς το κουμπί ιστορικού.

![Ένα πεδίο με μάσκα σε έναν διάλογο, που περιέχει μια ώρα](../../en/widgets/shots/masked-field.svg)

## Σε σήμανση

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.masked_field import MaskedField

#: When to start.
StartDialog(Dialog):
    modal_width: 36
    modal_height: 9
    title: "Start"

    MaskedField:
        id: when
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~A~t"
        label_width: 6
        mask: "99:99"
```

## Σε Python

<!-- shot: 42x11 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.masked_field import MaskedField


def example() -> Dialog:
    dialog = Dialog(title="Start", modal_width=36, modal_height=9)
    when = MaskedField(parent=dialog, x=2, y=2, width=13, label_text="~A~t", label_width=6, mask="99:99")
    when.value = "23:59"
    return dialog
```

Το `value` φτάνει στη γραμμή μέσα του (`field.entry.value`) και προς τις δύο κατευθύνσεις.

## Ιδιότητες

| Ιδιότητα | Προεπιλογή | Τι είναι |
|---|---|---|
| `value` | `""` | Το κείμενο στη γραμμή (ψευδώνυμο του `entry.value`). |
| `label_text` | `""` | Η λεζάντα, με ένα τμήμα `~A~`. |
| `label_width` | `12` | Οι στήλες που πιάνει η λεζάντα πριν αρχίσει η γραμμή. |
| `mask` | `""` | Το σχήμα: `9` η θέση ενός ψηφίου, οτιδήποτε άλλο ένας σταθερός χαρακτήρας. |
| `base` | `10` | Ποια ψηφία δέχεται μια θέση, από `0` έως `base - 1`. |
| `page_keys` | `True` | Αν τα PgUp και PgDn αλλάζουν τη γραμμή κατά δέκα ή περνούν προς τα έξω. |
| `key` | `""` | Τι επεξεργάζεται το πεδίο, κατά όνομα, για μια σελίδα που δίνει αρχικές τιμές στα πεδία της και τα συλλέγει. |

Τα μέρη του έχουν id: `caption` (το `Label`) και `entry` (το `MaskedLine`).

## Πλήκτρα

Το Alt+γράμμα βάζει το πληκτρολόγιο στη γραμμή· κάθε άλλο πλήκτρο ανήκει στο [MaskedLine](masked-line.md).

## Δείτε επίσης

- [`MaskedField` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [Διάλογοι και στοιχεία ελέγχου](../09-dialogs-and-controls.md)
