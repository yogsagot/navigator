<!-- source: 150e2eb92d86 -->
# Spacer

Spațiu gol: un widget care își umple suprafața cu fundalul său și cu nimic altceva. Într-o aranjare (layout) ia
spațiul rămas, îndepărtându-și vecinii unul de altul. Aici ține *Help* în stânga unui rând de butoane și *OK* și
*Cancel* în dreapta.

![O casetă de dialog ale cărei butoane stau depărtate: Help în stânga, OK și Cancel în dreapta](../../en/widgets/shots/spacer.svg)

## În marcaj

Butoanele își cer lățimea (`basis`) și nicio parte din rest (`grow: 0`); spațiatorul nu spune nimic, deci crește.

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

## În Python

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

## Proprietăți

Nu are proprietăți proprii. Este desenat cu fundalul stilului său rezolvat, deci o regulă de foaie de stil sau un
`inline_style` îl poate colora; într-o aranjare primește indicațiile `basis` și `grow` pe care le primește orice
copil (`grow` este 1, dacă nu spune altfel).

`Spacer` este scris numai în Python: o subclasă obișnuită a lui `Widget`, cu un `render`, fără jumătate de marcaj.
Este cel mai mic exemplu de componentă care este doar Python.

## Vedeți și

- [`Spacer` în referința bibliotecii](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [Componente](../08-components.md)
