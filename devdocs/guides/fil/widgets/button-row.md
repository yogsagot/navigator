<!-- source: ae6b7e0dd26f -->
# ButtonRow

Ang sariling hilera ng mga button ng dialog box: magkakapareho ang lapad ng bawat button, may dalawang cell sa
pagitan, at nakagitna. Isang [HorizontalLayout](horizontal-layout.md) na naglalagay ng mga button na kung hindi ay
ilalagay ng dialog box nang mano-mano.

![Dialog box na may sariling hilera ng tatlong button: Replace, Skip at Cancel](../../en/widgets/shots/button-row.svg)

## Sa markup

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

Inaalis ng `buttons: "none"` ang sariling OK at Cancel ng dialog box; ang mga ito ang inililista ng `buttons_row`
sa halip, kaya sila ang huli sa tab order gaya ng sariling mga button ng dialog box.

## Sa Python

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

## Mga property

| Property | Default | Ano ito |
|---|---|---|
| `button_width` | `11` | Ang mga cell na nakukuha ng bawat button (siyam para sa mukha at mga marker, isa para sa anino, isa para sa hangin); sinusukat ng `0` ang bawat isa ayon sa caption nito. |
| `spacing` | `2` | Ang mga cell sa pagitan ng dalawang button. |
| `justify` | `"center"` | Kung saan nakatayo ang hilera; walang lumalaki, kaya nananatiling nakagitna ang mga button. |

Dalawang linya ang taas ng hilera maliban kung iba ang sinasabi nito. Nananaig sa `button_width` ang sariling `basis`
(at `grow`) ng isang child sa `style:` nito, at ibinibigay ng nakatagong button ang puwesto nito para manatiling
nakagitna ang iba.

## Tingnan din

- [`ButtonRow` sa sanggunian ng library](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [Mga dialog at control](../09-dialogs-and-controls.md)
