<!-- source: ae6b7e0dd26f -->
# ButtonRow

Dialoogiakna enda nuppude rida: kõik nupud ühelaiused, kahe lahtri vahega, keskele paigutatud.
[HorizontalLayout](horizontal-layout.md), mis paigutab nupud, mida dialoog muidu käsitsi paigutaks.

![Dialoogiaken oma kolme nupu reaga: Replace, Skip ja Cancel](../../en/widgets/shots/button-row.svg)

## Märgistuses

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

`buttons: "none"` jätab ära dialoogiakna enda nupud OK ja Cancel; `buttons_row` loetleb selle asemel need, nii et
need tulevad tabulatsioonijärjekorras viimasena, nagu dialoogi enda nupud tuleksid.

## Pythonis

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

## Omadused

| Omadus | Vaikimisi | Mis see on |
|---|---|---|
| `button_width` | `11` | Lahtrid, mille iga nupp saab (üheksa nupu pinna ja märkide jaoks, üks varju ja üks õhu jaoks); `0` määrab iga nupu suuruse selle pealdise järgi. |
| `spacing` | `2` | Lahtrid kahe nupu vahel. |
| `justify` | `"center"` | Kus rida seisab; midagi ei kasva, nii et nupud jäävad keskele. |

Rida on kahe rea kõrgune, kui see ise teisiti ei ütle. Lapse enda `basis` (ja `grow`) tema `style:`-plokis on
ülimuslik `button_width` ees, ja peidetud nupp loovutab oma koha, nii et ülejäänud jäävad keskele.

## Vaata ka

- [`ButtonRow` teegi teatmikus](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [Dialoogiaknad ja juhtelemendid](../09-dialogs-and-controls.md)
