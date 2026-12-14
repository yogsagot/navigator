<!-- source: ced21dbcbf18 -->
# ScrollBar

Μια γραμμή με ένα βέλος σε κάθε άκρη και έναν ολισθητή που δείχνει πού βρίσκεται μια προβολή μέσα σε κάτι μακρύτερο
από την ίδια: το `TScrollBar` του Turbo Vision. Είναι ένα μέσο για το ποντίκι και δεν παίρνει ποτέ το πληκτρολόγιο·
τα πλήκτρα τα έχει η προβολή δίπλα της. Ένα [ListViewer](list-viewer.md) έχει ήδη μία· αυτή η σελίδα είναι για μια
δική σας προβολή.

![Μια κατακόρυφη και μια οριζόντια γραμμή κύλισης σε έναν διάλογο](../../en/widgets/shots/scroll-bar.svg)

## Σε σήμανση

**Μια γραμμή κύλισης εκπέμπει αντί να μετακινείται μόνη της.** Ένα κλικ, ένα σύρσιμο ή η ροδέλα εγείρουν ένα
`ScrollEvent` που μεταφέρει την τιμή που ζητήθηκε· ο κάτοχος αποφασίζει, και μετακινεί τη γραμμή (και την προβολή της)
ορίζοντας το `value`:

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.scroll_bar import ScrollBar

#: A page of a long text, and the bar beside it.
PageDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Page"

    ScrollBar:
        id: bar
        y: 1
        width: 1
        height: 7
        anchors:
            right: 1
        maximum: 100
        page: 10
        on_scroll: bar.value = event.value
```

Ένα συνδεδεμένο `value` (`value: parent.top`) είναι η συνηθισμένη μορφή: ο χειριστής μετακινεί αντί γι' αυτό εκείνο
στο οποίο είναι συνδεδεμένο.

## Σε Python

<!-- shot: 44x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.scroll_bar import ScrollBar, ScrollEvent


def example() -> Dialog:
    dialog = Dialog(title="Page", modal_width=40, modal_height=12)
    down = ScrollBar(parent=dialog, x=37, y=1, width=1, height=7, maximum=100, value=40, page=10)
    ScrollBar(parent=dialog, x=2, y=5, width=30, height=1, orientation="horizontal", maximum=100, value=75, page=10)

    async def scrolled(event: ScrollEvent) -> bool:
        down.value = event.value      # the owner decides; the bar does not move itself
        return True

    down.on_scroll = scrolled
    return dialog
```

Το `await bar.scroll_to(value)` ζητά το ίδιο από κώδικα: εκπέμπει, και δεν μετακινεί τίποτα.

## Ιδιότητες

| Ιδιότητα | Προεπιλογή | Τι είναι |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` ή `horizontal`. |
| `value` | `0` | Πού αρχίζει η προβολή, από 0 έως `maximum`. |
| `maximum` | `0` | Η μεγαλύτερη `value`. Μηδέν: τίποτα για κύλιση, πλήρης διαδρομή και κανένας ολισθητής. |
| `page` | `1` | Πόσο μετακινεί ένα κλικ στη διαδρομή, και πόσο μακρύς σχεδιάζεται ο ολισθητής. |
| `step` | `1` | Πόσο μετακινεί ένα κλικ σε ένα βέλος. |

| Ιδιότητα στυλ | Προεπιλογή | Τι είναι |
|---|---|---|
| `chars` | του τερματικού | Από ποιους χαρακτήρες σχεδιάζονται τα βέλη, η διαδρομή και ο ολισθητής. |

Τα τμήματά της είναι τα `arrow` και `thumb`, ώστε ένα φύλλο στυλ να τα χρωματίζει χωριστά από τη διαδρομή.

## Συμβάντα και ποντίκι

| Συμβάν | Μεταφέρει | Πότε |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: πού ζήτησε να πάει ο χρήστης | Ένα κλικ, ένα σύρσιμο του ολισθητή, η ροδέλα |

- Ένα πάτημα σε βέλος μετακινεί κατά `step`, στη διαδρομή κατά `page`, και τα δύο επαναλαμβάνονται όσο κρατιέται
  πατημένο πάνω στο τμήμα που πατήθηκε.
- Ένα πάτημα στον ολισθητή τον σέρνει: η γραμμή κρατά το ποντίκι μέχρι να αφεθεί το κουμπί.
- Η ροδέλα μετακινεί τρία βήματα ανά εγκοπή.

## Δείτε επίσης

- [`ScrollBar` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [Συμβάντα, εντολές και πλήκτρα](../05-events-commands-keys.md)
