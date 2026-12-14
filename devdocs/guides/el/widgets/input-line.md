<!-- source: c5da391243bf -->
# InputLine

Μία γραμμή επεξεργάσιμου κειμένου με δρομέα κειμένου (caret): το `TInputLine` του Turbo Vision. Συνήθως βρίσκεται
σε έναν διάλογο, συχνά μέσα σε ένα [Field](field.md), που προσθέτει λεζάντα και κουμπί ιστορικού.

![Μια γραμμή εισαγωγής σε έναν διάλογο, που περιέχει το «readme.txt»](../../en/widgets/shots/input-line.svg)

## Σε σήμανση

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask for a new name.
RenameDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Rename"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~N~ew name"
        link: new_name

    InputLine:
        id: new_name
        x: 13
        y: 2
        anchors:
            right: 2
        max_length: 255
```

Το `value` λαμβάνει αρχική τιμή, δεν συνδέεται ποτέ: το widget το αναθέτει σε κάθε πάτημα πλήκτρου. Δώστε αρχικό
κείμενο από την Python (`dialog.new_name.value = "readme.txt"`) ή ως όρισμα-λέξη-κλειδί του κατασκευαστή.

## Σε Python

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Rename", modal_width=40, modal_height=8)
    name = InputLine(parent=dialog, x=13, y=2, width=25, value="readme.txt", max_length=255)
    Label(parent=dialog, x=2, y=2, width=10, text="~N~ew name", link=name)
    return dialog
```

Διαβάστε το κείμενο πίσω από το `accept()` ή αφού απαντήσει ο διάλογος: `name.value`.

## Ιδιότητες

| Ιδιότητα | Προεπιλογή | Τι είναι |
|---|---|---|
| `value` | `""` | Το κείμενο. Λαμβάνει αρχική τιμή, δεν συνδέεται ποτέ. |
| `max_length` | `0` | Το μακρύτερο κείμενο που δέχεται· `0` για χωρίς όριο. |
| `password` | `False` | Δείχνει κάθε χαρακτήρα ως `*` και δεν αντιγράφει τίποτα από αυτόν. |

## Πλήκτρα

| Πλήκτρο | Τι κάνει |
|---|---|
| Left, Right, Home, End | Μετακινούν τον δρομέα κειμένου· τα Ctrl+Left/Right ανά λέξη· με Shift, επιλέγουν |
| Backspace, Delete | Διαγράφουν έναν χαρακτήρα ή την επιλογή |
| Ctrl+Insert, Ctrl+C | Αντιγράφουν την επιλογή |
| Shift+Insert, Ctrl+V | Επικόλληση |
| Down | Αναπτύσσει το ιστορικό, όταν η γραμμή έχει |

Ένα πάτημα του ποντικιού βάζει τον δρομέα κειμένου κάτω από τον δείκτη, ένα σύρσιμο επιλέγει και ένα διπλό κλικ
επιλέγει μια λέξη.

## Δείτε επίσης

- [`InputLine` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [Διάλογοι και στοιχεία ελέγχου](../09-dialogs-and-controls.md)
