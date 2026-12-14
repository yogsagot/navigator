<!-- source: c5561b764015 -->
# HorizontalLayout

Παιδιά το ένα δίπλα στο άλλο, από αριστερά προς τα δεξιά, το καθένα όσο ψηλό είναι η διάταξη. Η διάταξη υπολογίζει
το πλάτος κάθε παιδιού, οπότε τα παιδιά της δεν παίρνουν `x`, `width` ή `anchors`: το καθένα ζητά χώρο με τις
υποδείξεις στυλ `basis` και `grow`. Μια διάταξη δεν σχεδιάζει τίποτα η ίδια.

![Μια γραμμή αναζήτησης: μια ετικέτα, μια γραμμή εισαγωγής που παίρνει τον υπόλοιπο χώρο και ένα κουμπί](../../en/widgets/shots/horizontal-layout.svg)

## Σε σήμανση

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout

#: A search row: the label and the button keep their size, the input line takes the rest.
SearchDialog(Dialog):
    modal_width: 50
    modal_height: 9
    title: "Search"
    buttons: "ok-cancel"

    HorizontalLayout:
        x: 2
        y: 2
        height: 1
        spacing: 1
        anchors:
            right: 2

        Label:
            text: "~F~ind"
            link: pattern
            style:
                basis: 5
                grow: 0

        InputLine:
            id: pattern

        Button:
            text: "~N~ext"
            flat: True
            style:
                basis: 10
                grow: 0
```

Τεντώστε τον διάλογο και μεγαλώνει μόνο η γραμμή εισαγωγής. Ένα παιδί που δεν δηλώνει τίποτα έχει `grow: 1` και
μοιράζεται ό,τι περισσεύει εξίσου με τα αδέλφια του. Ένας κανόνας φύλλου στυλ το δηλώνει για μια ολόκληρη κλάση
μονομιάς: `Dialog Button { basis: 10; grow: 0 }`.

Κάθε παιδί είναι όσο ψηλό είναι η διάταξη. Η γραμμή έχει ύψος ένα, οπότε το κουμπί είναι `flat`, επειδή η σκιά ενός
κουμπιού χρειάζεται δεύτερη γραμμή.

## Σε Python

<!-- shot: 56x11 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=50, modal_height=9)
    row = HorizontalLayout(parent=dialog, x=2, y=2, width=46, height=1, spacing=1)
    pattern = InputLine(value="*.py")
    Label(parent=row, text="~F~ind", link=pattern, inline_style={"basis": 5, "grow": 0})
    row.add(pattern)
    Button("~N~ext", parent=row, flat=True, inline_style={"basis": 10, "grow": 0})
    return dialog
```

Σε ένα widget που έχει ήδη κατασκευαστεί, το `merge_style({"basis": 10, "grow": 0})` προσθέτει τις υποδείξεις σε
όσες έχει ήδη.

## Ιδιότητες

| Ιδιότητα | Προεπιλογή | Τι είναι |
|---|---|---|
| `spacing` | `0` | Κενά κελιά ανάμεσα σε δύο ορατά παιδιά. |
| `justify` | `"start"` | `start`, `center` ή `end`: πού κάθονται τα παιδιά όταν κανένα δεν μεγαλώνει και δεν γεμίζουν τη γραμμή. |

Κάθε παιδί φέρει δύο υποδείξεις στυλ, που τις διαβάζει η διάταξη:

| Υπόδειξη | Προεπιλογή | Τι είναι |
|---|---|---|
| `basis` | `0` | Τα κελιά που ζητά το παιδί, που δίνονται πρώτα, με τη σειρά. |
| `grow` | `1` | Το βάρος του σε ό,τι περισσεύει αφού δοθεί κάθε basis· το `0` το κρατά στο basis του. |

Ένα κρυφό παιδί δεν παίρνει ούτε χώρο ούτε διάστημα. Η αλλαγή στυλ ή η απόκρυψη ενός παιδιού διατάσσει ξανά τα
υπόλοιπα.

## Δείτε επίσης

- [`HorizontalLayout` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [Διάλογοι και στοιχεία ελέγχου](../09-dialogs-and-controls.md#διατάξεις)
