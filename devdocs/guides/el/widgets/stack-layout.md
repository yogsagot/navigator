<!-- source: 420e7b47ef62 -->
# StackLayout

Κάθε παιδί σε όλη την περιοχή, το ένα πάνω στο άλλο. Η σειρά των παιδιών είναι ο τρόπος που στοιβάζονται: το πρώτο
σχεδιάζεται πρώτο. Η ίδια η διάταξη δεν σχεδιάζει τίποτα. Δείξτε μία στρώση τη φορά συνδέοντας το `visible` των
υπολοίπων· εδώ τα κουμπιά επιλογής διαλέγουν ποια λίστα δείχνει η στοίβα.

![Ένας διάλογος με δύο κουμπιά επιλογής πάνω από μια λίστα: η στοίβα δείχνει τη λίστα που διαλέγει το πρώτο κουμπί](../../en/widgets/shots/stack-layout.svg)

## Σε σήμανση

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.radio_buttons import RadioButtons
from navml.widgets.layout.stack_layout import StackLayout

#: One list or the other, in the same place.
ViewDialog(Dialog):
    modal_width: 40
    modal_height: 14
    title: "View"
    buttons: "ok"

    RadioButtons:
        id: view
        x: 2
        y: 2
        width: 36
        height: 1
        items: ["~F~olders", "F~i~les"]

    StackLayout:
        x: 2
        y: 4
        width: 36
        height: 5

        ListViewer:
            items: ["bin", "docs", "src"]
            visible: view.value == 0

        ListViewer:
            items: ["LICENSE", "Makefile", "README.md"]
            visible: view.value == 1
```

## Σε Python

Το `bind` είναι αυτό στο οποίο μεταγλωττίζεται μια γραμμή σήμανσης όπως η `visible: view.value == 0`:

<!-- shot: 46x16 -->
```python
from navkit.reactive import bind
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.radio_buttons import RadioButtons
from navml.widgets.layout.stack_layout import StackLayout


def example() -> Dialog:
    dialog = Dialog(title="View", buttons="ok", modal_width=40, modal_height=14)
    view = RadioButtons(parent=dialog, x=2, y=2, width=36, height=1, items=["~F~olders", "F~i~les"])
    stack = StackLayout(parent=dialog, x=2, y=4, width=36, height=5)
    folders = ListViewer(parent=stack, items=["bin", "docs", "src"])
    files = ListViewer(parent=stack, items=["LICENSE", "Makefile", "README.md"])
    folders.visible = bind(lambda w: view.value == 0)
    files.visible = bind(lambda w: view.value == 1)
    return dialog
```

Μια κρυφή στρώση είναι εκτός σχεδίασης και εκτός της σειράς του Tab, οπότε το πληκτρολόγιο φτάνει πάντα μόνο σε αυτήν
που εμφανίζεται.

## Ιδιότητες

Η διάταξη δεν έχει δικές της ιδιότητες, και οι υποδείξεις `basis` και `grow` των παιδιών της αγνοούνται: μια στρώση
δεν έχει μερίδιο να ζητήσει. Κάθε ορατό παιδί παίρνει ολόκληρο το ορθογώνιο της διάταξης.

## Δείτε επίσης

- [`StackLayout` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md), που δείχνει μία σελίδα τη φορά πίσω από καρτέλες
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [Αντιδραστικές τιμές](../04-reactive.md)
