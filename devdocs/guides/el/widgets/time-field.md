<!-- source: 2238d4e7a151 -->
# TimeField

Μια λεζάντα, μια γραμμή που κρατά μια ώρα και το κουμπί `▐↓▌` που αναπτύσσει ένα καντράν ρολογιού για να επιλέξετε από
αυτό: ένα [Field](field.md) του οποίου το κουμπί ιστορικού είναι ένα [TimeButton](time-button.md). Η γραμμή είναι μια
[MaskedLine](masked-line.md) με ψηφία στις θέσεις που τους δίνει το `time_format`.

![Ένα πεδίο ώρας που κρατά 09:30:00 σε έναν διάλογο](../../en/widgets/shots/time-field.svg)

## Σε σήμανση

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.time_field import TimeField

#: Ask when the alarm rings.
AlarmDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Alarm"

    TimeField:
        id: rings
        x: 2
        y: 2
        width: 24
        height: 1
        label_text: "~R~ings at"
        label_width: 10
        time_format: "%H:%M:%S"
```

Όπως ένα [DateField](date-field.md), ένα `TimeField` δεν έχει δικό του ύψος: γράψτε `height: 1`. Το `value` είναι το
κείμενο της γραμμής στη γραφή του `time_format`· ορίστε το μόλις κατασκευαστεί το πεδίο.

Μια μορφή 12 ωρών (`%I:%M %p`) διαβάζεται και γράφεται με `am`/`pm`· μια μορφή χωρίς `%S` αφήνει τα δευτερόλεπτα έξω
και από το καντράν.

## Σε Python

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.time_field import TimeField


def example() -> Dialog:
    dialog = Dialog(title="Alarm", modal_width=40, modal_height=8)
    rings = TimeField(parent=dialog, x=2, y=2, width=24, height=1, label_text="~R~ings at", label_width=10,
                      time_format="%H:%M:%S")
    rings.value = "09:30:00"    # an alias of the line's value: set once the field is built
    return dialog
```

## Ιδιότητες

| Ιδιότητα | Προεπιλογή | Τι είναι |
|---|---|---|
| `label_text` | `""` | Η λεζάντα, με ένα τμήμα `~A~`. |
| `label_width` | `12` | Πόσες στήλες παίρνει η λεζάντα πριν αρχίσει η γραμμή. |
| `time_format` | `"%H:%M:%S"` | Πώς γράφει η γραμμή μια ώρα, με τις οδηγίες του `strftime`. |
| `value` | `""` | Το κείμενο στη γραμμή (ψευδώνυμο του `value` της `MaskedLine` της). |

Τα παιδιά του έχουν id: `caption` (το [Label](label.md)), `entry` (η [MaskedLine](masked-line.md)) και `picker`
(το [TimeButton](time-button.md)).

## Πλήκτρα

| Πλήκτρο | Τι κάνει |
|---|---|
| ψηφία | Πληκτρολογούνται πάνω στις θέσεις που τους δίνει η μορφή |
| Up, Down | Αλλάζει την ώρα κατά τη θέση κάτω από τον δρομέα κειμένου (caret), με αναδίπλωση γύρω από την ημέρα |
| Alt+Down | Αναπτύσσει το καντράν ρολογιού |
| Alt+γράμμα | Το σημειωμένο γράμμα της λεζάντας εστιάζει τη γραμμή |

Η αλλαγή μεταφέρει όπως σε ένα ρολόι: `23:59:30` συν ένα λεπτό κάνει `00:00:30`.

## Δείτε επίσης

- [`TimeField` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Διάλογοι και στοιχεία ελέγχου](../09-dialogs-and-controls.md)
