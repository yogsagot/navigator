<!-- source: 1cf80c3f3072 -->
# Dialog

Ένα κεντραρισμένο, αποκλειστικό (modal) πλαίσιο με περίγραμμα, μια σειρά κουμπιών και μια απάντηση: το `TDialog`
του Turbo Vision. Κάθε άλλο στοιχείο ελέγχου αυτής της βιτρίνας συνήθως βρίσκεται μέσα σε έναν. Ένας διάλογος είναι
ένα [Modal](modal.md) με κουμπιά.

![Ένας διάλογος που ρωτά αν θα διαγραφεί ένα αρχείο, με Yes και No](../../en/widgets/shots/dialog.svg)

## Σε σήμανση

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Ask before erasing a file.
EraseDialog(Dialog):
    modal_width: 44
    modal_height: 10
    title: "Erase"
    buttons: "yes-no"
    help_topic: "file-operations.md#erase"

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Erase readme.txt?"

    CheckBoxes:
        id: options
        x: 2
        y: 4
        height: 1
        anchors:
            right: 2
        items: ["~W~ipe the contents first"]
```

## Σε Python

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="Erase", buttons="yes-no", modal_width=44, modal_height=10)
    StaticText(parent=dialog, x=2, y=2, width=40, text="Erase readme.txt?")
    CheckBoxes(parent=dialog, x=2, y=4, width=40, height=1, items=["~W~ipe the contents first"])
    return dialog
```

## Εκτέλεση και ανάγνωση της απάντησης

Το `execute(app)` εμφανίζει τον διάλογο και απαντά όταν αυτός κλείσει. Ένας χειριστής δεν το περιμένει ποτέ με
await: ξεκινά μια εργασία που το περιμένει, αλλιώς ο βρόχος καρέ μπλοκάρει (deadlock).

```python
from navkit.widget import Widget
from navml.widgets.dialog.dialog import Dialog


class Files(Widget):
    async def on_erase(self, event) -> bool:
        self.spawn(self._erase())            # start it; do not await it here
        return True

    async def _erase(self) -> None:
        dialog = Dialog(title="Erase", prompt="Erase readme.txt?", buttons="yes-no")
        if await dialog.execute(self.application):
            ...                              # Yes
```

Τι απαντά εξαρτάται από τη σειρά κουμπιών· το OK απαντά ό,τι επιστρέφει το `accept()`:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## Ιδιότητες

| Ιδιότητα | Προεπιλογή | Τι είναι |
|---|---|---|
| `title` | `""` | Ο τίτλος στην πάνω άκρη. |
| `buttons` | `"ok-cancel"` | Η σειρά: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` ή `none`. |
| `prompt` | `""` | Μια γραμμή κειμένου πάνω από τα κουμπιά. |
| `modal_width`, `modal_height` | `50`, `10` | Το μέγεθος που ζητά· τοποθετείται στο κέντρο. |
| `first_focus` | `None` | Το στοιχείο ελέγχου στο οποίο πηγαίνει πρώτα το πληκτρολόγιο. |
| `help_topic` | `""` | Τι δείχνει το F1 όσο το πληκτρολόγιο βρίσκεται εδώ. |
| `closable` | `True` | Αν σχεδιάζεται η γωνία `[■]` και αν τον κλείνει. |
| `close_on_outside_click` | `False` | Αν ένα κλικ έξω από αυτόν τον ακυρώνει, όπως το Esc. |
| `buttons_row` | τα δικά του | Τα κουμπιά του ίδιου του διαλόγου, τελευταία στη σειρά του Tab· απαριθμήστε τα δικά σας με `buttons: "none"`. |

| Απάντηση | Γραμμή |
|---|---|
| `accept()` / `None` | OK / *Ακύρωση* ή Esc |
| `True` / `False` / `None` | *Ναι* / *Όχι* / *Ακύρωση* ή Esc |

## Πλήκτρα

| Πλήκτρο | Τι κάνει |
|---|---|
| Tab, Shift+Tab | Το επόμενο ή το προηγούμενο στοιχείο ελέγχου· τα κουμπιά του διαλόγου έρχονται τελευταία |
| Alt+γράμμα | Το στοιχείο ελέγχου του οποίου η λεζάντα σημειώνει αυτό το γράμμα με `~` |
| Enter | Το προεπιλεγμένο κουμπί (OK, *Ναι*) |
| Esc | Ακύρωση: ο διάλογος απαντά `None` |

## Δείτε επίσης

- [`Dialog` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [Διάλογοι και στοιχεία ελέγχου](../09-dialogs-and-controls.md)
