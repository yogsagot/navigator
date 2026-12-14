<!-- source: 5b7e60cc24ee -->
# ListViewer

Μια λίστα με κύλιση και δρομέα, μέσα σε δικό της περίγραμμα: το `TListViewer` του Turbo Vision. Σχεδιάζει μόνη της τις
γραμμές της, οπότε μια γραμμή είναι οποιαδήποτε τιμή, ποτέ widget· μια γραμμή κύλισης εμφανίζεται στο δεξί περίγραμμα
μόλις η λίστα γίνει μεγαλύτερη από τις γραμμές της. Τα [TreeView](tree-view.md), [FileList](file-list.md) και
[HistoryList](history-list.md) είναι λίστες αυτού του είδους.

![Μια λίστα χρωματικών σχημάτων σε έναν διάλογο, ο δρομέας στο "nord"](../../en/widgets/shots/list-viewer.svg)

## Σε σήμανση

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

#: Pick a colour scheme.
SchemeDialog(Dialog):
    modal_width: 36
    modal_height: 14
    title: "Colour scheme"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~S~chemes"
        link: schemes

    ListViewer:
        id: schemes
        framed: False
        x: 3
        y: 3
        height: 6
        anchors:
            right: 3
        items: ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]
```

Σε έναν διάλογο μια λίστα δεν έχει δικό της περίγραμμα (`framed: False`), όπως στο DOS Navigator: το περίγραμμα του
διαλόγου αρκεί, και η γραμμή κύλισης παίρνει την τελευταία στήλη. Τα `items` και `cursor` λαμβάνουν αρχική τιμή, δεν
συνδέονται ποτέ: η λίστα μετακινεί μόνη της τον δρομέα, και μια λίστα αντικαθίσταται, δεν αλλάζει επί τόπου, για να
μετρήσει ως αλλαγμένη (`schemes.items = [*schemes.items, "ember"]`).

## Σε Python

<!-- shot: 42x16 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

SCHEMES = ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]


def example() -> Dialog:
    dialog = Dialog(title="Colour scheme", modal_width=36, modal_height=14)
    schemes = ListViewer(parent=dialog, x=3, y=3, width=30, height=6, framed=False, items=SCHEMES, cursor=3)
    Label(parent=dialog, x=2, y=2, width=20, text="~S~chemes", link=schemes)
    schemes.focus()
    return dialog
```

Το `selected` είναι το στοιχείο κάτω από τον δρομέα (`schemes.selected == "nord"`), ή `None` σε κενή λίστα.

Τι γράφει μια γραμμή, οι λεζάντες του περιγράμματος και τι σημαίνει το Enter είναι μέθοδοι προς παράκαμψη:

```python
from typing import Any

from navml.widgets.dialog.list_viewer import ListViewer


class SchemeList(ListViewer):
    def row_text(self, index: int, item: Any) -> str:
        return f" {index + 1}. {item}"       # str(item) by default

    def title_text(self) -> str:
        return "Schemes"                     # written into the top frame

    def footer_text(self) -> str:
        return f"{len(self.items)} schemes"  # written into the bottom frame

    async def choose(self) -> bool:
        """Enter, or a double click on a row: close the dialog with it."""
        self.parent.close(self.selected)
        return True
```

## Ιδιότητες

| Ιδιότητα | Προεπιλογή | Τι είναι |
|---|---|---|
| `items` | `[]` | Τι εμφανίζεται. Λαμβάνει αρχική τιμή, δεν συνδέεται ποτέ· αντικαταστήστε το για να το αλλάξετε. |
| `cursor` | `0` | Η γραμμή όπου βρίσκεται ο δρομέας. Λαμβάνει αρχική τιμή, δεν συνδέεται ποτέ. |
| `scroll` | `0` | Η πρώτη γραμμή που εμφανίζεται· ακολουθεί μόνη της τον δρομέα. |
| `header` | `0` | Γραμμές που κρατιούνται κάτω από το πάνω περίγραμμα, για επικεφαλίδες στηλών. |
| `framed` | `True` | Αν η λίστα σχεδιάζει δικό της περίγραμμα· χωρίς αυτό, η γραμμή κύλισης παίρνει την τελευταία στήλη. |
| `tooltips` | `[]` | Μία συμβουλή ανά στοιχείο, με τη σειρά των στοιχείων. |
| `page_keys` | `True` | Αν τα PgUp και PgDn κυλούν τη λίστα κατά σελίδα· χωρίς αυτό, περνούν προς τα έξω (σε μια προβολή καρτελών). |
| `error` | `None` | Ένα μήνυμα που εμφανίζεται στη θέση των γραμμών. |

Η γραμμή του δρομέα φαίνεται μόνο όσο η λίστα έχει το πληκτρολόγιο.

## Πλήκτρα

| Πλήκτρο | Τι κάνει |
|---|---|
| Up, Down | Η προηγούμενη ή η επόμενη γραμμή |
| PgUp, PgDn | Μία σελίδα πάνω ή κάτω |
| Home, End | Η πρώτη ή η τελευταία γραμμή |
| Enter | `choose()`: τίποτα, μέχρι να το ορίσει μια υποκλάση |

Ένα κλικ μετακινεί τον δρομέα και ένα κρατημένο κουμπί τον σέρνει, κυλώντας πέρα από τις άκρες· ένα διπλό κλικ είναι
`choose()`· η ροδέλα του ποντικιού κυλά τρεις γραμμές.

## Δείτε επίσης

- [`ListViewer` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [Διάλογοι και στοιχεία ελέγχου](../09-dialogs-and-controls.md)
