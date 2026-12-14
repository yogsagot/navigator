<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

Μια γραμμή της οποίας τα ψηφία έχουν σταθερές θέσεις: μια ημερομηνία, μια ώρα, τα δικαιώματα ενός αρχείου. Τα
διαχωριστικά είναι μέρος της γραμμής και δεν μπορείτε να γράψετε πάνω τους· μπαίνει μόνο ψηφίο, και μόνο σε θέση για
ψηφίο. Από κάτω είναι ένα [InputLine](input-line.md), οπότε μπαίνει εκεί όπου θα έμπαινε εκείνο.

![Δύο γραμμές με μάσκα σε έναν διάλογο: μια ημερομηνία και τα δικαιώματα ενός αρχείου σε οκταδικό](../../en/widgets/shots/masked-line.svg)

## Σε σήμανση

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine

#: Set a file's date and mode.
StampDialog(Dialog):
    modal_width: 36
    modal_height: 11
    title: "Stamp"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~D~ate"
        link: date

    MaskedLine:
        id: date
        x: 11
        y: 2
        width: 12
        mask: "99-99-9999"

    Label:
        x: 2
        y: 4
        width: 8
        text: "~M~ode"
        link: mode

    MaskedLine:
        id: mode
        x: 11
        y: 4
        width: 6
        mask: "9999"
        base: 8
```

Το `mask` είναι το σχήμα: το `9` είναι θέση για ένα ψηφίο, το `A` θέση για το `a` ή το `p` του `am`/`pm` μιας
12ωρης ώρας, και οτιδήποτε άλλο σχεδιάζεται όπως είναι και παρακάμπτεται. Το `mask_for("%d-%m-%Y")` (στο ίδιο
άρθρωμα) παράγει μια μάσκα από μια μορφή `strftime`.

## Σε Python

<!-- shot: 42x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine


def example() -> Dialog:
    dialog = Dialog(title="Stamp", modal_width=36, modal_height=11)
    date = MaskedLine(parent=dialog, x=11, y=2, width=12, mask="99-99-9999", value="31-12-1999")
    mode = MaskedLine(parent=dialog, x=11, y=4, width=6, mask="9999", base=8, value="0644")
    Label(parent=dialog, x=2, y=2, width=8, text="~D~ate", link=date)
    Label(parent=dialog, x=2, y=4, width=8, text="~M~ode", link=mode)
    return dialog
```

Το `value` είναι ολόκληρο το κείμενο, μαζί με τα διαχωριστικά. Μια κενή γραμμή μένει κενή μέχρι να μπει ένα ψηφίο·
μετά από αυτό, μια κενή θέση είναι ένα διάστημα, οπότε ελέγξτε το `value` πριν το διαβάσετε ως ημερομηνία.

## Ιδιότητες

| Ιδιότητα | Προεπιλογή | Τι είναι |
|---|---|---|
| `mask` | `""` | Το σχήμα: `9` θέση ψηφίου, `A` θέση `am`/`pm`, οτιδήποτε άλλο κυριολεκτικός χαρακτήρας. |
| `base` | `10` | Ποια ψηφία δέχεται μια θέση, από `0` έως `base - 1`· οκτώ για τα δικαιώματα ενός αρχείου. |
| `page_keys` | `True` | Αν τα PgUp και PgDn αλλάζουν τη θέση κατά δέκα· όταν είναι ανενεργό, περνούν προς τα έξω. |
| `value` | `""` | Το κείμενο, όπως στο [InputLine](input-line.md). |

## Πλήκτρα

| Πλήκτρο | Τι κάνει |
|---|---|
| Ένα ψηφίο | Αντικαθιστά τη θέση κάτω από τον δρομέα κειμένου· ο δρομέας προχωρά στην επόμενη |
| `a`, `p` | Ορίζει τη θέση `am`/`pm`, όπου κι αν βρίσκεται ο δρομέας κειμένου |
| Left, Right, Home, End | Μετακίνηση ανάμεσα στις θέσεις |
| Up, Down | Αλλάζει τον αριθμό κάτω από τον δρομέα κειμένου κατά την αξία της θέσης, με κρατούμενο και αναδίπλωση |
| PgUp, PgDn | Αλλάζει κατά το δεκαπλάσιο αυτής |
| Delete, Backspace | Αδειάζει τη θέση κάτω από τον δρομέα κειμένου· το Backspace έπειτα πηγαίνει μία θέση πίσω |
| Alt+Down | Αναπτύσσει τον επιλογέα του κουμπιού του, σε ένα [DateField](date-field.md) ή ένα [TimeField](time-field.md) |

Κάθε άλλο πλήκτρο απορρίπτεται, μαζί με γράμματα και επικολλήσεις, εκτός από τα πλήκτρα του ίδιου του διαλόγου.

## Δείτε επίσης

- [`MaskedLine` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [Διάλογοι και στοιχεία ελέγχου](../09-dialogs-and-controls.md)
