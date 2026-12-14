<!-- source: 3fe14bd186e9 -->
# TabView

Σελίδες πίσω από μια σειρά καρτελών, με μία σελίδα ορατή κάθε φορά: ένας διάλογος που κρατά πολλές ομάδες ρυθμίσεων. Κάθε
παιδί είναι μια σελίδα, και η καρτέλα της έχει ως λεζάντα το `title` της σελίδας. Ένα `TabPage` είναι η σελίδα που δεν
είναι τίποτα παραπάνω: ένα δοχείο με τίτλο, του οποίου τα στοιχεία ελέγχου κρατούν τα id του διαλόγου.

![Ένας διάλογος με τρεις καρτέλες, με ορατή τη σελίδα του General](../../en/widgets/shots/tab-view.svg)

## Σε σήμανση

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.tab_view import TabView

#: Options, a page to a group.
OptionsDialog(Dialog):
    modal_width: 50
    modal_height: 13
    title: "Options"

    TabView:
        id: tabs
        y: 1
        height: 8
        anchors:
            left: 0
            right: 0
        tooltips: ["How it starts", "What it shows", "Where files go"]

        TabPage:
            id: general
            title: "General"

            CheckBoxes:
                id: startup
                x: 2
                y: 2
                height: 2
                anchors:
                    right: 2
                items: ["~R~estore the desktop", "~S~how the clock"]

        TabPage:
            id: display
            title: "Display"

        TabPage:
            id: paths
            title: "Paths"

            Field:
                id: temp
                x: 2
                y: 2
                anchors:
                    right: 2
                label_text: "~T~emporary"
                label_width: 11
```

Η πρώτη γραμμή μιας σελίδας είναι η γραμμή βάσης των καρτελών: τοποθετήστε τα στοιχεία ελέγχου της από `y: 1` και κάτω,
όπως σε έναν διάλογο του οποίου η πρώτη γραμμή είναι το περίγραμμά του. Κάθε id ανήκει στον διάλογο, σε όποια σελίδα κι
αν βρίσκεται (`dialog.temp.value`).

## Σε Python

<!-- shot: 56x16 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.tab_view import TabView


def example() -> Dialog:
    dialog = Dialog(title="Options", modal_width=50, modal_height=13)
    tabs = TabView(parent=dialog, x=0, y=1, width=50, height=8)
    general = TabPage(parent=tabs, title="General")
    CheckBoxes(parent=general, x=2, y=2, width=44, height=2,
               items=["~R~estore the desktop", "~S~how the clock"], value=0b10)
    TabPage(parent=tabs, title="Display")
    TabPage(parent=tabs, title="Paths")
    return dialog
```

Οποιοδήποτε widget μπορεί να είναι σελίδα: ένα δικό του συστατικό με ιδιότητα `title` λειτουργεί εξίσου καλά με ένα
`TabPage`. Αλλάξτε σελίδα με `tabs.select(index)`, ποτέ αναθέτοντας τιμή στο `current`: το `select` επίσης κρύβει τις
άλλες και μετακινεί το πληκτρολόγιο.

## Ιδιότητες

| Ιδιότητα | Προεπιλογή | Τι είναι |
|---|---|---|
| `current` | `0` | Ο δείκτης της σελίδας που εμφανίζεται. Αλλάξτε τον με `select()`. |
| `side` | `"top"` | `top`: καρτέλες σε πλαίσιο πάνω από τη σελίδα· `left`: μια στήλη καρτελών δίπλα της· `simple`: σκέτες λεζάντες πάνω από μια γραμμή. |
| `tooltips` | `[]` | Η συμβουλή κάθε καρτέλας, σε αντιστοιχία με τις σελίδες. |
| `joins_frame` | `False` | Αν τα άκρα της λωρίδας βρίσκονται πάνω στο περίγραμμα του γονέα, συναντώντας το σε σχήμα Τ. |
| `TabPage.title` | `""` | Η λεζάντα στην καρτέλα της σελίδας. |

Ιδιότητες στυλ: `border` (`single`) για τις καρτέλες και τη γραμμή βάσης· τμήματα `::tab`, `::selected`, `::arrow` και
`::current`.

| Μέθοδος | Τι κάνει |
|---|---|
| `select(index)` | Δείχνει μόνο τη σελίδα *index* και της δίνει το πληκτρολόγιο |
| `pages` | Οι σελίδες, με τη σειρά των καρτελών |
| `page_of(widget)` | Η σελίδα όπου βρίσκεται ένα widget |

## Πλήκτρα

| Πλήκτρο | Τι κάνει |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | Η επόμενη ή η προηγούμενη σελίδα, από οπουδήποτε σε μια σελίδα (επίσης Ctrl+Tab, Ctrl+Shift+Tab) |
| PgDn, PgUp | Το ίδιο, εκτός αν τα παίρνει το στοιχείο ελέγχου που έχει το πληκτρολόγιο |
| Left, Right, Home, End | Με το πληκτρολόγιο στη λωρίδα: άλλη καρτέλα |
| Tab | Από τη λωρίδα μέσα στη σελίδα, εκεί όπου ήταν τελευταία φορά το πληκτρολόγιο σε αυτήν |

Η λωρίδα έρχεται τελευταία στη σειρά Tab του διαλόγου, μετά τα κουμπιά του. Ένα κλικ σε μια καρτέλα την επιλέγει· οι
καρτέλες που δεν χωρούν κυλούν ανάμεσα σε `←` και `→`.

## Δείτε επίσης

- [`TabView` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
