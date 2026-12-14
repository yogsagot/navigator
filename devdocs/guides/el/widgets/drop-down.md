<!-- source: ea6e78e6edaf -->
# DropDown

Το πλαίσιο που ένα κουμπί αναπτύσσει πάνω από μια γραμμή του διαλόγου: με περίγραμμα, με σκιά, τοποθετημένο πάνω από
τον διάλογο ως αποκλειστικό (modal), και που κλείνει ξανά με Esc, με μια επιλογή ή με ένα κλικ έξω από αυτό. Δεν είναι
widget που τοποθετείτε, αλλά η βάση που μοιράζονται οι τρεις αναπτυσσόμενες λίστες της βιβλιοθήκης --
[HistoryList](history-list.md) (μια λίστα), το `Calendar` του [DateButton](date-button.md) (ένας μήνας) και το
`TimePicker` του [TimeButton](time-button.md) (ένα καντράν ρολογιού) -- και η βάση μιας δικής σας.

![Ένα πεδίο επιλογής με τη λίστα χρηστών του αναπτυγμένη πάνω από τον διάλογο](../../en/widgets/shots/drop-down.svg)

## Σε σήμανση

Μια αναπτυσσόμενη λίστα δεν δηλώνεται ποτέ· δηλώνεται το κουμπί που την αναπτύσσει. Εδώ το `▐↓▌` ενός
[ChoiceField](choice-field.md) αναπτύσσει μια `HistoryList` με τα `choices` του:

```nml
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog

#: Give a file to another user.
OwnerDialog(Dialog):
    modal_width: 40
    modal_height: 11
    title: "Owner"

    ChoiceField:
        id: owner
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~O~wner"
        label_width: 8
        choices: ["root", "daemon", "www-data", "nobody", "backup"]
```

## Σε Python

<!-- shot: 46x13 -->
```python
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=40, modal_height=11)
    owner = ChoiceField(parent=dialog, x=2, y=2, width=36, label_text="~O~wner", label_width=8)
    owner.choices = ["root", "daemon", "www-data", "nobody", "backup"]
    owner.value = "www-data"
    dialog.owner = owner
    return dialog
```

Το `dialog.owner.entry.drop()` την αναπτύσσει από τον κώδικα, όπως ένα πλήκτρο ή ένα κλικ στη γραμμή.

## Μια δική σας αναπτυσσόμενη λίστα

Προσθέστε το `DropDown` ως mixin μετά την προβολή που είναι, τοποθετήστε το με `pin_rect` σε συντεταγμένες οθόνης και
δώστε το στο `overlay` της εφαρμογής. Το `close()` το κλείνει:

```python
from navkit.widget import Widget
from navml.widgets.dialog.drop_down import DropDown
from navml.widgets.dialog.list_viewer import ListViewer


class ColourList(ListViewer, DropDown):
    """The sixteen colour names, dropped under a line; Enter puts one in it."""

    def __init__(self, line: Widget, **kwargs) -> None:
        super().__init__(**kwargs)
        self.line = line

    async def choose(self) -> bool:
        if self.selected is not None:
            self.line.value = self.selected
        self.close()
        return True


def drop_colours(line: Widget) -> None:
    box = ColourList(line, items=["black", "blue", "green", "cyan"])
    x, y = line.offset()
    box.pin_rect(x + line.x - 1, y + line.y + 1, line.width + 2, 6)
    line.application.overlay(box)
```

## Ιδιότητες

| Ιδιότητα | Προεπιλογή | Τι είναι |
|---|---|---|
| `close_on_outside_click` | `True` | Αν ένα κλικ έξω από αυτό το κλείνει, όπως το Esc. |
| `shadow` | `True` | Ρίχνει τη σκιά ενός παραθύρου (χαρακτηριστικό κλάσης). |

Είναι αποκλειστικό από την αρχή: το πληκτρολόγιο μένει σε αυτό μέχρι να κλείσει.

## Πλήκτρα

| Πλήκτρο | Τι κάνει |
|---|---|
| Esc | Το κλείνει χωρίς να επιλέξει τίποτα |
| Enter, διπλό κλικ | Επιλογή (το `choose()` της ίδιας της προβολής) |

Τα πλήκτρα της ίδιας της προβολής έρχονται πρώτα: μια `HistoryList` κινείται με τα βέλη και αναζητά καθώς
πληκτρολογείτε.

## Δείτε επίσης

- [`DropDown` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md),
  [TimeButton](time-button.md)
- [Διάλογοι και στοιχεία ελέγχου](../09-dialogs-and-controls.md)
