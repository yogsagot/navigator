<!-- source: 3ba862d1356b -->
# HexLine

Τα bytes του κειμένου μιας άλλης γραμμής ως δεκαεξαδικά ζεύγη, που επεξεργάζονται ως δεκαεξαδικά: το `THexLine` του
DOS Navigator, που το πλαίσιο *Αναζήτηση* του προβολέα τοποθετεί κάτω από τη γραμμή *Αναζήτηση*. Δείχνει και
επεξεργάζεται το κείμενο της [InputLine](input-line.md) που ονομάζει το `link` του· η πληκτρολόγηση σε οποιαδήποτε από
τις δύο αλλάζει και τις δύο.

![Ένας διάλογος με μια γραμμή κειμένου και, κάτω από αυτήν, το ίδιο κείμενο ως δεκαεξαδικά bytes](../../en/widgets/shots/hex-line.svg)

## Σε σήμανση

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.hex_line import HexLine
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Search for text or bytes.
SearchDialog(Dialog):
    modal_width: 48
    modal_height: 11
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 6
        text: "~T~ext"
        link: text

    InputLine:
        id: text
        x: 9
        y: 2
        anchors:
            right: 2

    Label:
        x: 2
        y: 4
        width: 6
        text: "~H~ex"
        link: bytes

    HexLine:
        id: bytes
        x: 9
        y: 4
        height: 1
        anchors:
            right: 2
        link: text
```

## Σε Python

<!-- shot: 54x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.hex_line import HexLine
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Find", modal_width=48, modal_height=11)
    text = InputLine(parent=dialog, x=9, y=2, width=37, value="Navigator")
    hexes = HexLine(parent=dialog, x=9, y=4, width=37, height=1, link=text)
    Label(parent=dialog, x=2, y=2, width=6, text="~T~ext", link=text)
    Label(parent=dialog, x=2, y=4, width=6, text="~H~ex", link=hexes)
    return dialog
```

Το `data` κρατά τα bytes. Είναι το κείμενο στην `encoding`, αλλά μια δεκαεξαδική επεξεργασία μπορεί να δημιουργήσει
bytes που δεν είναι κείμενο σε αυτήν (`FF` σε UTF-8): το `data` τα κρατά, και η γραμμή κειμένου δείχνει `U+FFFD` για ό,τι
δεν αποκωδικοποιείται. Διαβάζετε το `data`, όχι το κείμενο, όταν αυτό που θέλετε είναι τα bytes.

## Ιδιότητες

| Ιδιότητα | Προεπιλογή | Τι είναι |
|---|---|---|
| `link` | `None` | Η `InputLine` της οποίας το κείμενο δείχνει· στη σήμανση, ένα `id` από το ίδιο έγγραφο. |
| `encoding` | `"utf-8"` | Σε ποια κωδικοποίηση είναι το κείμενο ως bytes. |
| `data` | `b""` | Τα bytes, που αντικαθίστανται ολόκληρα σε κάθε επεξεργασία. |
| `cursor` | `0` | Το byte στο οποίο βρίσκεται ο δρομέας. |
| `low` | `False` | Αν ο δρομέας βρίσκεται στο χαμηλό ημι-byte (nibble) του byte. |

## Πλήκτρα

| Πλήκτρο | Τι κάνει |
|---|---|
| `0`-`9`, `A`-`F` | Ορίζει το υψηλό ημι-byte, μετά το χαμηλό, μετά προχωρά· πέρα από το τέλος προστίθεται πρώτα ένα byte `00` |
| Left, Right | Ένα ημι-byte |
| Backspace | Διαγράφει το προηγούμενο byte (αυτό κάτω από τον δρομέα, όταν είναι στο χαμηλό του ημι-byte) |
| Delete | Διαγράφει το byte κάτω από τον δρομέα |
| Up | Το προηγούμενο στοιχείο ελέγχου, όπως το Shift+Tab |

Κάθε άλλο εκτυπώσιμο πλήκτρο καταπίνεται. Τα Tab, Enter και Esc ανήκουν στον διάλογο. Οι δύο δρομείς ακολουθούν ο
ένας τον άλλον, και η γραμμή μένει από αριστερά προς τα δεξιά σε κατοπτρισμένη οθόνη.

## Δείτε επίσης

- [`HexLine` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [Διάλογοι και στοιχεία ελέγχου](../09-dialogs-and-controls.md)
