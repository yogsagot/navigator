<!-- source: ca0c83f4b971 -->
# StaticText

Ένα τμήμα κειμένου που αναδιπλώνεται και δεν παίρνει ποτέ το πληκτρολόγιο: το `TStaticText` του Turbo Vision. Τα
λόγια του ίδιου του διαλόγου μπαίνουν σε ένα τέτοιο. Μια λεζάντα που ανήκει σε ένα στοιχείο ελέγχου και του δίνει
την εστίαση είναι αντί γι' αυτό ένα [Label](label.md).

![Στατικό κείμενο σε έναν διάλογο: μια αναδιπλωμένη παράγραφος και μια κεντραρισμένη γραμμή](../../en/widgets/shots/static-text.svg)

## Σε σήμανση

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Say what the program is.
AboutDialog(Dialog):
    modal_width: 46
    modal_height: 12
    title: "About"
    buttons: "ok"

    StaticText:
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        wrap: True
        text: "A two-panel file manager for POSIX terminals, in the manner of DOS Navigator."

    StaticText:
        x: 2
        y: 6
        anchors:
            right: 2
        align: "center"
        links: True
        text: "https://github.com/yogsagot/navigator"
```

Το `StaticText` έχει ύψος μία γραμμή, εκτός αν δηλώνει διαφορετικά: δώστε του `height` για αναδιπλωμένο κείμενο.

## Σε Python

<!-- shot: 52x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="About", buttons="ok", modal_width=46, modal_height=12)
    StaticText(parent=dialog, x=2, y=2, width=42, height=3, wrap=True,
               text="A two-panel file manager for POSIX terminals, in the manner of DOS Navigator.")
    StaticText(parent=dialog, x=2, y=6, width=42, align="center", links=True,
               text="https://github.com/yogsagot/navigator")
    return dialog
```

Αλλάξτε αυτό που λέει αναθέτοντας το `text`· επανασχεδιάζεται.

## Ιδιότητες

| Ιδιότητα | Προεπιλογή | Τι είναι |
|---|---|---|
| `text` | `""` | Το κείμενο. Μπορεί να περιέχει αλλαγές γραμμής και ένα τμήμα `~A~`, σχεδιασμένο στο χρώμα συντόμευσης. |
| `align` | `"left"` | `left`, `center` ή `right`, για κάθε γραμμή χωριστά. |
| `wrap` | `False` | Σπάει μια γραμμή μακρύτερη από το widget στην επόμενη· όταν είναι ανενεργό, η γραμμή αποκόπτεται. |
| `links` | `False` | Γράφει μια διεύθυνση `http://` ή `https://` του κειμένου ως υπερσύνδεσμο που μπορεί να ανοίξει το τερματικό. |

## Δείτε επίσης

- [`StaticText` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [Διάλογοι και στοιχεία ελέγχου](../09-dialogs-and-controls.md)
