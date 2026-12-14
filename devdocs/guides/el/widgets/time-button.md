<!-- source: 5f9aca1879be -->
# TimeButton

Το `▐↓▌` δίπλα σε μια γραμμή ώρας, και ο `TimePicker` που αναπτύσσει: μια μικρή όψη ρολογιού με τις ώρες, τα λεπτά
και τα δευτερόλεπτα δίπλα δίπλα και ένα βέλος πάνω και κάτω από το καθένα. Το κουμπί διαβάζει τη γραμμή του σύμφωνα
με το `time_format`, ανοίγει σε εκείνη την ώρα (ή στην τρέχουσα) και γράφει πίσω την ώρα που επιλέχθηκε με την ίδια
γραφή. Ένα [TimeField](time-field.md) είναι μια λεζάντα, μια γραμμή και αυτό το κουμπί σε ένα.

![Μια γραμμή ώρας με τον επιλογέα της αναπτυγμένο στις 09:30:00](../../en/widgets/shots/time-button.svg)

## Σε σήμανση

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for
from navml.widgets.dialog.time_button import TimeButton

#: A time line and its picker, laid out by hand.
MeetingDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Meeting"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~B~egins at"
        link: hour

    MaskedLine:
        id: hour
        x: 13
        y: 2
        width: 10
        mask: mask_for("%H:%M:%S")

    TimeButton:
        id: picker
        x: 23
        y: 2
        width: 3
        height: 1
        link: hour
        time_format: "%H:%M:%S"
```

Το `link` ονομάζει τη γραμμή που διαβάζει και συμπληρώνει το κουμπί. Το Alt+Down στη γραμμή αναπτύσσει τον επιλογέα,
όπως και ένα κλικ στο κουμπί.

## Σε Python

<!-- shot: 44x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for
from navml.widgets.dialog.time_button import TimeButton


def example() -> Dialog:
    dialog = Dialog(title="Meeting", modal_width=40, modal_height=8)
    hour = MaskedLine(parent=dialog, x=13, y=2, width=10, mask=mask_for("%H:%M:%S"), value="09:30:00")
    Label(parent=dialog, x=2, y=2, width=10, text="~B~egins at", link=hour)
    TimeButton(parent=dialog, x=23, y=2, width=3, height=1, link=hour, time_format="%H:%M:%S")
    return dialog
```

Το `button.open()` αναπτύσσει τον επιλογέα από κώδικα· επιστρέφει τον `TimePicker`, ή `None` όταν η γραμμή δεν μπορεί
να δεχτεί ώρα.

## TimePicker

| Ιδιότητα του `TimePicker` | Προεπιλογή | Τι είναι |
|---|---|---|
| `values` | `(0, 0, 0)` | Οι ώρες, τα λεπτά και τα δευτερόλεπτα, πάντα σε 24ωρη μορφή. |
| `column` | `0` | Ποιο από αυτά αλλάζουν τα πλήκτρα: 0, 1 ή 2. |
| `seconds` | `True` | Αν τα δευτερόλεπτα εμφανίζονται και αλλάζουν. |
| `twelve` | `False` | Αν η ώρα εμφανίζεται από 1 έως 12, με μια στήλη `am`/`pm` τελευταία. |

Το κουμπί ορίζει τα `seconds` και `twelve` από τη μορφή του: το `%S` εμφανίζει τα δευτερόλεπτα, το `%p` τη στήλη
`am`/`pm`.

## Ιδιότητες

| Ιδιότητα | Προεπιλογή | Τι είναι |
|---|---|---|
| `link` | `None` | Η γραμμή που διαβάζει και συμπληρώνει το κουμπί. |
| `time_format` | `"%H:%M:%S"` | Πώς γράφει η γραμμή μια ώρα, με τις οδηγίες του `strftime`. |

## Πλήκτρα

Στη γραμμή:

| Πλήκτρο | Τι κάνει |
|---|---|
| Alt+Down | Αναπτύσσει τον επιλογέα |
| Up, Down | Αλλάζει την ώρα κατά τη θέση κάτω από τον δρομέα κειμένου |

Στον επιλογέα:

| Πλήκτρο | Τι κάνει |
|---|---|
| Left, Right, Tab, Shift+Tab | Διαλέγει ώρες, λεπτά ή δευτερόλεπτα |
| Up, Down | Αλλάζει το επιλεγμένο κατά ένα, με αναδίπλωση |
| PgUp, PgDn | Το αλλάζει κατά δέκα |
| δύο ψηφία | Το ορίζουν και προχωρούν στο επόμενο |
| N | Τώρα |
| A, P | Π.μ. ή μ.μ., σε 12ωρη όψη |
| Enter | Επιλέγει: η ώρα μπαίνει στη γραμμή |
| Esc | Κλείνει, αφήνοντας τη γραμμή όπως ήταν |

Ένα κλικ σε έναν αριθμό τον διαλέγει, ένα κλικ στο `▲` ή στο `▼` τον αλλάζει, και η ροδέλα του ποντικιού πάνω από
έναν αριθμό αλλάζει εκείνον.

## Δείτε επίσης

- [`TimeButton` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [Διάλογοι και στοιχεία ελέγχου](../09-dialogs-and-controls.md)
