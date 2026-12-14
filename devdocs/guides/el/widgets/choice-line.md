<!-- source: ff1567019586 -->
# ChoiceLine

Μια γραμμή στην οποία επιλέγετε, ποτέ δεν πληκτρολογείτε: το κείμενό της μπορεί να προέρχεται μόνο από μια σταθερή
λίστα, την οποία αναπτύσσει το κουμπί `▐↓▌` δίπλα της. Μοιάζει με [InputLine](input-line.md) και παίρνει την εστίαση
όπως εκείνη, οπότε ένα τυπογραφικό λάθος δεν μπορεί να συμβεί. Οι περισσότεροι διάλογοι τη χρησιμοποιούν μέσω του
[ChoiceField](choice-field.md), που προσθέτει τη λεζάντα και το κουμπί.

![Μια γραμμή επιλογής με την τιμή «root» και το κουμπί ανάπτυξής της](../../en/widgets/shots/choice-line.svg)

## Σε σήμανση

Η λίστα ανήκει στο κουμπί, ένα `History` με `choices`, συνδεδεμένο με τη γραμμή:

```nml
from navml.widgets.dialog.choice_line import ChoiceLine
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.label import Label

#: Give a file to another user.
OwnerDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Owner"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~O~wner"
        link: owner

    ChoiceLine:
        id: owner
        x: 11
        y: 2
        width: 24

    History:
        x: 35
        y: 2
        width: 3
        height: 1
        link: owner
        choices: ["root", "daemon", "www-data", "nobody"]
```

## Σε Python

<!-- shot: 46x10 -->
```python
from navml.widgets.dialog.choice_line import ChoiceLine
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=40, modal_height=8)
    owner = ChoiceLine(parent=dialog, x=11, y=2, width=24, value="root")
    History(parent=dialog, x=35, y=2, width=3, height=1, link=owner,
            choices=["root", "daemon", "www-data", "nobody"])
    Label(parent=dialog, x=2, y=2, width=8, text="~O~wner", link=owner)
    return dialog
```

Το `owner.drop()` αναπτύσσει τη λίστα από τον κώδικα· το `owner.value` είναι η επιλογή.

## Ιδιότητες

Το `ChoiceLine` δεν προσθέτει καμία ιδιότητα σε εκείνες του [InputLine](input-line.md): το `value` είναι το
κείμενο, ένα από τα `choices` του κουμπιού ή αυτό με το οποίο έλαβε αρχική τιμή. Η λίστα είναι τα `choices` του
συνδεδεμένου `History`.

## Πλήκτρα

| Πλήκτρο | Τι κάνει |
|---|---|
| Οποιοδήποτε πλήκτρο εκτός από τα παρακάτω, μαζί και το Enter | Αναπτύσσει τη λίστα· ένα εκτυπώσιμο πλήκτρο ξεκινά και την αναζήτησή της, οπότε το `ro` καταλήγει στο `root` |
| Tab, Shift+Tab, Esc, Alt+γράμμα | Αφήνονται στον διάλογο |
| Up, Down | Αφήνονται στον διάλογο |

Ένα κλικ αναπτύσσει επίσης τη λίστα· μια επικόλληση απορρίπτεται. Στην αναπτυγμένη λίστα, το Enter ή ένα διπλό κλικ
παίρνει την καταχώριση και το Esc αφήνει τη γραμμή όπως ήταν.

## Δείτε επίσης

- [`ChoiceLine` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [Διάλογοι και στοιχεία ελέγχου](../09-dialogs-and-controls.md)
