<!-- source: 150e2eb92d86 -->
# Spacer

Κενός χώρος: ένα widget που γεμίζει την περιοχή του με το φόντο του και τίποτε άλλο. Σε μια διάταξη παίρνει τον
χώρο που απομένει, απομακρύνοντας τους γείτονές του. Εδώ κρατά το *Help* στα αριστερά μιας σειράς κουμπιών και τα
*OK* και *Cancel* στα δεξιά.

![Ένας διάλογος με τα κουμπιά του χωριστά: Help αριστερά, OK και Cancel δεξιά](../../en/widgets/shots/spacer.svg)

## Σε σήμανση

Τα κουμπιά ζητούν το πλάτος τους (`basis`) και κανένα μερίδιο από τα υπόλοιπα (`grow: 0`)· το spacer δεν λέει
τίποτα, οπότε μεγαλώνει.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.spacer import Spacer

#: Buttons of its own, apart.
SaveDialog(Dialog):
    modal_width: 50
    modal_height: 8
    title: "Save"
    buttons: "none"

    StaticText:
        x: 2
        y: 2
        width: 46
        text: "Save the changes to readme.txt?"

    HorizontalLayout:
        x: 2
        y: 4
        width: 46
        height: 2
        spacing: 1

        Button:
            text: "~H~elp"
            style:
                basis: 10
                grow: 0
        Spacer:
        Button:
            text: "~O~K"
            default: True
            style:
                basis: 10
                grow: 0
        Button:
            text: "~C~ancel"
            style:
                basis: 10
                grow: 0
```

## Σε Python

<!-- shot: 56x10 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.spacer import Spacer


def example() -> Dialog:
    dialog = Dialog(title="Save", buttons="none", modal_width=50, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=46, text="Save the changes to readme.txt?")
    row = HorizontalLayout(parent=dialog, x=2, y=4, width=46, height=2, spacing=1)
    for caption in ("~H~elp", None, "~O~K", "~C~ancel"):
        if caption is None:
            Spacer(parent=row)                       # grows: the room between
        else:
            button = Button(caption, parent=row, default=caption == "~O~K")
            button.merge_style({"basis": 10, "grow": 0})
    return dialog
```

## Ιδιότητες

Καμία δική του. Σχεδιάζεται με το φόντο του τελικού του στυλ, οπότε ένας κανόνας φύλλου στυλ ή ένα `inline_style`
μπορεί να το χρωματίσει· σε μια διάταξη παίρνει τις υποδείξεις `basis` και `grow` που παίρνει κάθε παιδί (το `grow`
είναι 1, εκτός αν οριστεί διαφορετικά).

Το `Spacer` είναι γραμμένο μόνο σε Python: μια συνηθισμένη υποκλάση του `Widget` με ένα `render`, χωρίς μισό σε
σήμανση. Είναι το μικρότερο παράδειγμα συστατικού που είναι μόνο Python.

## Δείτε επίσης

- [`Spacer` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [Συστατικά](../08-components.md)
