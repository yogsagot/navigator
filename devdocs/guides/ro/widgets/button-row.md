<!-- source: ae6b7e0dd26f -->
# ButtonRow

Rândul de butoane propriu al unei casete de dialog: toate butoanele de aceeași lățime, la două celule unul de altul,
centrate. Un [HorizontalLayout](horizontal-layout.md) care așază butoanele pe care altfel caseta de dialog le-ar
așeza de mână.

![O casetă de dialog cu propriul rând de trei butoane: Replace, Skip și Cancel](../../en/widgets/shots/button-row.svg)

## În marcaj

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Ask what to do with a file that is already there.
OverwriteDialog(Dialog):
    modal_width: 50
    modal_height: 8
    title: "Copy"
    buttons: "none"
    buttons_row: (replace, skip, abandon)

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "readme.txt is already there."

    ButtonRow:
        anchors:
            left: 0
            right: 0
            bottom: 2
        Button:
            id: replace
            text: "~R~eplace"
            default: True
            on_click: root.close("replace")
        Button:
            id: skip
            text: "~S~kip"
            on_click: root.close("skip")
        Button:
            id: abandon
            text: "Cancel"
            on_click: root.close(None)
```

`buttons: "none"` elimină butoanele OK și Cancel proprii ale casetei de dialog; `buttons_row` le enumeră în schimb pe
acestea, astfel încât ele vin ultimele în ordinea Tab, cum ar veni cele proprii ale casetei.

## În Python

<!-- shot: 56x10 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="none", modal_width=50, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=46, text="readme.txt is already there.")
    row = ButtonRow(parent=dialog, x=0, y=4, width=50)
    Button("~R~eplace", parent=row, default=True)
    Button("~S~kip", parent=row)
    Button("Cancel", parent=row)
    return dialog
```

## Proprietăți

| Proprietate | Implicit | Ce este |
|---|---|---|
| `button_width` | `11` | Celulele pe care le primește fiecare buton (nouă pentru față și marcaje, una pentru umbră, una de spațiu liber); `0` dimensionează fiecare buton după titlul lui. |
| `spacing` | `2` | Celulele dintre două butoane. |
| `justify` | `"center"` | Unde stă rândul; nimic nu crește, deci butoanele rămân centrate. |

Rândul are două rânduri înălțime, dacă nu spune altfel. Propriile `basis` (și `grow`) ale unui copil, din blocul
său `style:`, au prioritate față de `button_width`, iar un buton ascuns își cedează locul, astfel încât celelalte
rămân centrate.

## Vedeți și

- [`ButtonRow` în referința bibliotecii](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [Casete de dialog și controale](../09-dialogs-and-controls.md)
