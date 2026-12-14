<!-- source: 2d50aa797923 -->
# DateButton

Το `▐↓▌` δίπλα σε μια γραμμή ημερομηνίας, και το `Calendar` που αναπτύσσει: το `TCalendarView` του Turbo Vision με
έναν δρομέα που επιλέγει. Το κουμπί διαβάζει τη γραμμή του σύμφωνα με το `date_format`, ανοίγει σε εκείνη την ημέρα
(ή στη σημερινή) και γράφει πίσω την ημέρα που επιλέχθηκε με την ίδια γραφή. Ένα [DateField](date-field.md) είναι
μια λεζάντα, μια γραμμή και αυτό το κουμπί σε ένα.

![Μια γραμμή ημερομηνίας με το ημερολόγιό της αναπτυγμένο, στον Μάρτιο του 2026](../../en/widgets/shots/date-button.svg)

## Σε σήμανση

```nml
from navml.widgets.dialog.date_button import DateButton
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for

#: A date line and its calendar, laid out by hand.
StartDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Start"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~S~tarts on"
        link: day

    MaskedLine:
        id: day
        x: 13
        y: 2
        width: 12
        mask: mask_for("%d-%m-%Y")

    DateButton:
        id: picker
        x: 25
        y: 2
        width: 3
        height: 1
        link: day
        date_format: "%d-%m-%Y"
```

Το `link` ονομάζει τη γραμμή που διαβάζει και συμπληρώνει το κουμπί. Το Alt+Down στη γραμμή αναπτύσσει το
ημερολόγιο, όπως και ένα κλικ στο κουμπί.

## Σε Python

<!-- shot: 44x22 -->
```python
from navml.widgets.dialog.date_button import DateButton
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for


def example() -> Dialog:
    dialog = Dialog(title="Start", modal_width=40, modal_height=8)
    day = MaskedLine(parent=dialog, x=13, y=2, width=12, mask=mask_for("%d-%m-%Y"), value="15-03-2026")
    Label(parent=dialog, x=2, y=2, width=10, text="~S~tarts on", link=day)
    DateButton(parent=dialog, x=25, y=2, width=3, height=1, link=day, date_format="%d-%m-%Y")
    return dialog
```

Το `button.open()` αναπτύσσει το ημερολόγιο από κώδικα· επιστρέφει το `Calendar`, ή `None` όταν η γραμμή δεν μπορεί
να δεχτεί ημερομηνία.

## Calendar

Το ημερολόγιο δείχνει έναν μήνα: τον μήνα και το έτος ανάμεσα σε δύο βέλη στην πάνω γραμμή, τα ονόματα των ημερών της
εβδομάδας, έξι εβδομάδες, και κάτω από αυτές την ημέρα κάτω από τον δρομέα γραμμένη κατά το `date_format` -- αυτό που
θα γράψει η επιλογή. Οι εβδομάδες αρχίζουν τη Δευτέρα (`first_weekday`, ή `CalendarView.default_first_weekday` για
κάθε ημερολόγιο). Ένα κλικ στον μήνα ή στο έτος αναπτύσσει μια λίστα τους. Το `CalendarView` είναι το ίδιο πλέγμα
χωρίς το περίγραμμα, για δικό του παράθυρο.

| Ιδιότητα του `CalendarView` | Προεπιλογή | Τι είναι |
|---|---|---|
| `day` | `2000-01-01` | Η ημέρα κάτω από τον δρομέα· ο μήνας που εμφανίζεται είναι ο μήνας της. |
| `first_weekday` | `0` | Η ημέρα της εβδομάδας της πρώτης στήλης: 0 είναι η Δευτέρα, 6 η Κυριακή. |
| `date_format` | `""` | Πώς γράφει την ημέρα η γραμμή κάτω από τις εβδομάδες· αν είναι κενό, δεν υπάρχει τέτοια γραμμή. |
| `system` | `"gregorian"` | Το ημερολόγιο του πλέγματος, ένα κλειδί του `navml.calendars.SYSTEMS`. |
| `label` | `""` | Το ημερολόγιο στο οποίο γράφει την ημέρα η γραμμή κάτω από τις εβδομάδες. |
| `compact` | `False` | Μόνο οι εβδομάδες που έχει ο μήνας, με τη γραμμή της ημέρας ακριβώς κάτω από αυτές. |

## Ιδιότητες

| Ιδιότητα | Προεπιλογή | Τι είναι |
|---|---|---|
| `link` | `None` | Η γραμμή που διαβάζει και συμπληρώνει το κουμπί. |
| `date_format` | `"%d-%m-%Y"` | Πώς γράφει η γραμμή μια ημερομηνία, με τις οδηγίες του `strftime`. |

## Πλήκτρα

Στη γραμμή:

| Πλήκτρο | Τι κάνει |
|---|---|
| Alt+Down | Αναπτύσσει το ημερολόγιο |
| Up, Down | Αλλάζει την ημερομηνία κατά τη θέση κάτω από τον δρομέα κειμένου |

Στο ημερολόγιο:

| Πλήκτρο | Τι κάνει |
|---|---|
| Left, Right, Up, Down | Μία ημέρα, μία εβδομάδα |
| PgUp, PgDn | Ένας μήνας |
| Ctrl+PgUp, Ctrl+PgDn | Ένα έτος |
| Home, End | Η πρώτη και η τελευταία ημέρα του μήνα |
| T | Σήμερα |
| M, Y | Αναπτύσσει τη λίστα των μηνών ή των ετών |
| Tab, Shift+Tab | Ανάμεσα στις ημέρες, τον μήνα και το έτος |
| Enter, Space | Επιλέγει την ημέρα: μπαίνει στη γραμμή |
| Esc | Κλείνει, αφήνοντας τη γραμμή όπως ήταν |

Ένα κλικ σε μια ημέρα την επιλέγει· ένα κλικ σε ένα βέλος, ή η ροδέλα του ποντικιού, αλλάζει τον μήνα.

## Δείτε επίσης

- [`DateButton` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md),
  [HistoryList](history-list.md)
- [Διάλογοι και στοιχεία ελέγχου](../09-dialogs-and-controls.md)
