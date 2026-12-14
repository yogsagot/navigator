<!-- source: b17231b80132 -->
# Label

Μια λεζάντα που ανήκει στο στοιχείο ελέγχου δίπλα της: το `TLabel` του Turbo Vision. Το σημειωμένο γράμμα της, ή ένα
κλικ πάνω της, φέρνει το πληκτρολόγιο στο στοιχείο ελέγχου που ονομάζει το `link` της, και φωτίζεται όσο εκείνο το
στοιχείο έχει το πληκτρολόγιο.

![Δύο ετικέτες δίπλα σε δύο γραμμές εισαγωγής σε διάλογο](../../en/widgets/shots/label.svg)

## Σε σήμανση

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask for a user and a host.
LoginDialog(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Log in"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~U~ser"
        link: user

    InputLine:
        id: user
        x: 11
        y: 2
        anchors:
            right: 2

    Label:
        x: 2
        y: 4
        width: 8
        text: "~H~ost"
        link: host

    InputLine:
        id: host
        x: 11
        y: 4
        anchors:
            right: 2
```

Το `link` δέχεται ένα `id` από το ίδιο έγγραφο. Μια λεζάντα με τη γραμμή της δίπλα δίπλα είναι αρκετά συνηθισμένη
ώστε να έχει δικό της widget: το [Field](field.md).

## Σε Python

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Log in", modal_width=40, modal_height=10)
    user = InputLine(parent=dialog, x=11, y=2, width=27, value="juris")
    host = InputLine(parent=dialog, x=11, y=4, width=27)
    Label(parent=dialog, x=2, y=2, width=8, text="~U~ser", link=user)
    Label(parent=dialog, x=2, y=4, width=8, text="~H~ost", link=host)
    return dialog
```

## Ιδιότητες

| Ιδιότητα | Προεπιλογή | Τι είναι |
|---|---|---|
| `text` | `""` | Η λεζάντα, με ένα τμήμα `~A~` που σημειώνει το γράμμα που φτάνει σε αυτήν. |
| `align` | `"left"` | `left`, `center` ή `right`. |
| `link` | `None` | Το στοιχείο ελέγχου στο οποίο ανήκει αυτή η λεζάντα· στη σήμανση, ένα `id` από το ίδιο έγγραφο. |

## Πλήκτρα

| Πλήκτρο | Τι κάνει |
|---|---|
| Alt+γράμμα | Φέρνει το πληκτρολόγιο στο συνδεδεμένο στοιχείο ελέγχου· το γράμμα είναι αυτό που σημειώνει το `~` |

Ένα κλικ στην ετικέτα κάνει το ίδιο. Η ίδια η ετικέτα δεν παίρνει ποτέ το πληκτρολόγιο.

## Δείτε επίσης

- [`Label` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [Διάλογοι και στοιχεία ελέγχου](../09-dialogs-and-controls.md)
