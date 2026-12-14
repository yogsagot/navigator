<!-- source: ae6b7e0dd26f -->
# ButtonRow

Η σειρά κουμπιών ενός διαλόγου: κάθε κουμπί με το ίδιο πλάτος, δύο κελιά μεταξύ τους, κεντραρισμένα. Ένα
[HorizontalLayout](horizontal-layout.md) που τοποθετεί τα κουμπιά που αλλιώς ο διάλογος θα τοποθετούσε με το χέρι.

![Ένας διάλογος με τη δική του σειρά τριών κουμπιών: Replace, Skip και Cancel](../../en/widgets/shots/button-row.svg)

## Σε σήμανση

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Ask what to do with a file that is already there.
OverwriteDialog(Dialog):
    modal_width: 50
    modal_height: 8
    title: "Copy"
    buttons: "none"
    buttons_row: (replace, skip, abandon)

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "readme.txt is already there."

    ButtonRow:
        anchors:
            left: 0
            right: 0
            bottom: 2
        Button:
            id: replace
            text: "~R~eplace"
            default: True
            on_click: root.close("replace")
        Button:
            id: skip
            text: "~S~kip"
            on_click: root.close("skip")
        Button:
            id: abandon
            text: "Cancel"
            on_click: root.close(None)
```

Το `buttons: "none"` αφαιρεί τα δικά του κουμπιά OK και *Ακύρωση* του διαλόγου· το `buttons_row` απαριθμεί αυτά τα κουμπιά στη
θέση τους, ώστε να έρχονται τελευταία στη σειρά του Tab, όπως θα έρχονταν τα δικά του.

## Σε Python

<!-- shot: 56x10 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="none", modal_width=50, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=46, text="readme.txt is already there.")
    row = ButtonRow(parent=dialog, x=0, y=4, width=50)
    Button("~R~eplace", parent=row, default=True)
    Button("~S~kip", parent=row)
    Button("Cancel", parent=row)
    return dialog
```

## Ιδιότητες

| Ιδιότητα | Προεπιλογή | Τι είναι |
|---|---|---|
| `button_width` | `11` | Τα κελιά που παίρνει κάθε κουμπί (εννέα για την όψη και τους δείκτες, ένα για τη σκιά, ένα για αέρα)· το `0` δίνει σε καθένα το μέγεθος της λεζάντας του. |
| `spacing` | `2` | Τα κελιά ανάμεσα σε δύο κουμπιά. |
| `justify` | `"center"` | Πού στέκεται η σειρά· τίποτα δεν μεγαλώνει, οπότε τα κουμπιά μένουν κεντραρισμένα. |

Η σειρά έχει ύψος δύο γραμμών, εκτός αν οριστεί διαφορετικά. Τα δικά του `basis` (και `grow`) ενός παιδιού στο
`style:` του υπερισχύουν του `button_width`, και ένα κρυμμένο κουμπί παραχωρεί τη θέση του ώστε τα υπόλοιπα να
μένουν κεντραρισμένα.

## Δείτε επίσης

- [`ButtonRow` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [Διάλογοι και στοιχεία ελέγχου](../09-dialogs-and-controls.md)
