<!-- source: 54ae5f94b021 -->
# ColorSelector

Ένα πλέγμα τέσσερα επί τέσσερα με τα δεκαέξι χρώματα του PC, με ένα από αυτά επιλεγμένο: το `TColorSelector` του
Turbo Vision. Ο σύντροφός του, το `ColorDisplay`, δείχνει ένα δείγμα κειμένου στα χρώματα που επιλέγονται. Το
*Επιλογές > Χρώματα* στον Navigator είναι φτιαγμένο από αυτά.

![Ένας επιλογέας χρώματος κειμένου και ένας φόντου, με ένα δείγμα κειμένου στο επιλεγμένο ζεύγος](../../en/widgets/shots/color-selector.svg)

## Σε σήμανση

Το `color` είναι δείκτης στο `COLORS`, τα δεκαέξι ονόματα με τη σειρά του byte χαρακτηριστικών. Ένα `ColorDisplay`
συνδεδεμένο με δύο επιλογείς τους ακολουθεί καθώς αλλάζουν:

```nml
from navkit.style import Style
from navkit.stylesheet import COLOR_NAMES
from navml.widgets.dialog.color_selector import COLORS, ColorDisplay, ColorSelector
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label

#: Pick a pair of colours.
ColoursDialog(Dialog):
    modal_width: 36
    modal_height: 14
    title: "Colours"

    Label:
        x: 2
        y: 2
        width: 12
        text: "~F~oreground"
        link: fore

    ColorSelector:
        id: fore
        x: 2
        y: 3
        width: 12
        height: 4
        color: 14

    Label:
        x: 18
        y: 2
        width: 12
        text: "~B~ackground"
        link: back

    ColorSelector:
        id: back
        x: 18
        y: 3
        width: 12
        height: 4
        color: 1

    ColorDisplay:
        x: 2
        y: 8
        width: 28
        height: 1
        sample: Style(fg=COLOR_NAMES[COLORS[max(0, fore.color)]], bg=COLOR_NAMES[COLORS[max(0, back.color)]])
```

## Σε Python

<!-- shot: 42x16 -->
```python
from navkit.reactive import bind
from navkit.style import Style
from navkit.stylesheet import COLOR_NAMES
from navml.widgets.dialog.color_selector import COLORS, ColorDisplay, ColorSelector
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Colours", modal_width=36, modal_height=14)
    fore = ColorSelector(parent=dialog, x=2, y=3, width=12, height=4, color=COLORS.index("yellow"))
    back = ColorSelector(parent=dialog, x=18, y=3, width=12, height=4, color=COLORS.index("blue"))
    Label(parent=dialog, x=2, y=2, width=12, text="~F~oreground", link=fore)
    Label(parent=dialog, x=18, y=2, width=12, text="~B~ackground", link=back)
    sample = ColorDisplay(parent=dialog, x=2, y=8, width=28, height=1)
    sample.sample = bind(lambda _: Style(fg=COLOR_NAMES[COLORS[max(0, fore.color)]],
                                          bg=COLOR_NAMES[COLORS[max(0, back.color)]]))
    return dialog
```

Ένας επιλογέας έχει δώδεκα στήλες (τέσσερα κελιά των τριών) επί τέσσερις γραμμές. Το `choose(index)` είναι ό,τι κάνει
ένα πλήκτρο ή ένα κλικ· το `color` είναι `-1` όταν αυτό που κρατά ο καλών δεν είναι κανένα από τα δεκαέξι, και τότε
κανένα κελί δεν σημειώνεται.

## Ιδιότητες

| Widget | Ιδιότητα | Προεπιλογή | Τι είναι |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | Ο δείκτης του επιλεγμένου χρώματος στο `COLORS`, ή `-1` για κανένα. |
| `ColorDisplay` | `sample` | `Style()` | Το στυλ με το οποίο σχεδιάζεται το δείγμα. |
| `ColorDisplay` | `text` | `" Text "` | Ό,τι εμφανίζεται, επαναλαμβανόμενο σε όλη την όψη (μεταφρασμένο). |

Τα χρώματα σχεδιάζονται κατά όνομα, οπότε το `blue` είναι ό,τι σχεδιάζει για μπλε το τερματικό ή μια καρφιτσωμένη
παλέτα. Ένα `ColorDisplay` δεν παίρνει ποτέ το πληκτρολόγιο.

## Πλήκτρα

| Πλήκτρο | Τι κάνει |
|---|---|
| Left, Right | Το προηγούμενο ή το επόμενο χρώμα, με αναδίπλωση |
| Up, Down | Μία γραμμή πάνω ή κάτω· πέρα από την άκρη στην επόμενη στήλη, ώστε ένα κρατημένο πλήκτρο να περνά από κάθε χρώμα |

Ένα κλικ επιλέγει το κελί κάτω από τον δείκτη· όταν ο δείκτης σταθεί πάνω σε ένα, εμφανίζεται το όνομα του
χρώματος.

## Δείτε επίσης

- [`ColorSelector` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [Φύλλα στυλ](../06-stylesheets.md)
