<!-- source: 5cc31465d886 -->
# ChoiceField

Μια λεζάντα, μια [ChoiceLine](choice-line.md) και το κουμπί `▐↓▌` που αναπτύσσει τις επιλογές της, σε μία γραμμή:
ένα [Field](field.md) του οποίου η τιμή μπορεί να είναι μόνο μία από μια σταθερή λίστα. Γραμμένο μόνο σε σήμανση,
ένα `HorizontalLayout` τριών παιδιών.

![Δύο πεδία επιλογής σε διάλογο, owner "root" και group "staff"](../../en/widgets/shots/choice-field.svg)

## Σε σήμανση

```nml
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog

#: Give a file to another user and group.
OwnerDialog(Dialog):
    modal_width: 44
    modal_height: 10
    title: "Owner"

    ChoiceField:
        id: owner
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~O~wner"
        label_width: 8
        choices: ["root", "daemon", "www-data", "nobody"]

    ChoiceField:
        id: group
        y: 4
        anchors:
            left: 2
            right: 2
        label_text: "~G~roup"
        label_width: 8
        choices: ["root", "staff", "users"]
```

## Σε Python

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=44, modal_height=10)
    owner = ChoiceField(parent=dialog, x=2, y=2, width=40, label_text="~O~wner", label_width=8)
    owner.choices = ["root", "daemon", "www-data", "nobody"]
    owner.value = "root"
    group = ChoiceField(parent=dialog, x=2, y=4, width=40, label_text="~G~roup", label_width=8)
    group.choices = ["root", "staff", "users"]
    group.value = "staff"
    return dialog
```

Τα `value` και `choices` είναι ψευδώνυμα αυτών της γραμμής και του κουμπιού, ώστε ο καλών να μη χρειάζεται ποτέ να
φτάσει στο εσωτερικό: `dialog.owner.value`. Ένα ψευδώνυμο φτάνει στον στόχο του μόνο αφού το πεδίο φτιάξει τα παιδιά
του, γι' αυτό ορίστε τα μετά την κατασκευή του, όχι ως ορίσματα-λέξεις-κλειδιά του κατασκευαστή.

## Ιδιότητες

| Ιδιότητα | Προεπιλογή | Τι είναι |
|---|---|---|
| `label_text` | `""` | Η λεζάντα, με ένα γράμμα `~A~` που δίνει την εστίαση στη γραμμή. |
| `label_width` | `12` | Οι στήλες που πιάνει η λεζάντα πριν από τη γραμμή. |
| `value` | `""` | Το κείμενο στη γραμμή: ένα από τα `choices` ή ό,τι έλαβε ως αρχική τιμή. |
| `choices` | `[]` | Ό,τι αναπτύσσει το κουμπί. |
| `key` | `""` | Τι επεξεργάζεται, κατά όνομα, για μια σελίδα που δίνει αρχικές τιμές στα πεδία της και τα συλλέγει. |

Έχει ύψος μίας γραμμής· μη γράφετε `height: 1` κάτω από αυτό. Τα παιδιά του είναι τα `caption`, `entry` και
`history`.

## Πλήκτρα

Όπως της [ChoiceLine](choice-line.md): κάθε πλήκτρο εκτός από Tab, Shift+Tab, Esc, Up, Down και Alt+γράμμα αναπτύσσει
τη λίστα, και ένα εκτυπώσιμο πλήκτρο αναζητά σε αυτήν. Το Alt με το γράμμα της λεζάντας φέρνει το πληκτρολόγιο στη
γραμμή.

## Δείτε επίσης

- [`ChoiceField` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [Διάλογοι και στοιχεία ελέγχου](../09-dialogs-and-controls.md)
