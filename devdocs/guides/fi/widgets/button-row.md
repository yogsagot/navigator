<!-- source: ae6b7e0dd26f -->
# ButtonRow

Valintaikkunan oma painikerivi: jokainen painike samanlevyinen, kahden merkkipaikan päässä toisistaan, keskitettynä.
[HorizontalLayout](horizontal-layout.md), joka sijoittaa painikkeet, jotka valintaikkuna muuten sijoittaisi käsin.

![Valintaikkuna, jossa on oma kolmen painikkeen rivi: Replace, Skip ja Cancel](../../en/widgets/shots/button-row.svg)

## Merkintäkielellä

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

`buttons: "none"` jättää pois valintaikkunan omat OK- ja Cancel-painikkeet; `buttons_row` luettelee nämä niiden
sijaan, joten ne tulevat sarkainjärjestyksessä viimeisinä, kuten valintaikkunan omat tulisivat.

## Pythonilla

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

## Ominaisuudet

| Ominaisuus | Oletus | Mikä se on |
|---|---|---|
| `button_width` | `11` | Kunkin painikkeen merkkipaikat (yhdeksän pinnalle ja merkeille, yksi varjolle, yksi väliksi); `0` mitoittaa kunkin tekstinsä mukaan. |
| `spacing` | `2` | Merkkipaikat kahden painikkeen välissä. |
| `justify` | `"center"` | Missä rivi on; mikään ei kasva, joten painikkeet pysyvät keskellä. |

Rivi on kaksi riviä korkea, ellei toisin sanota. Lapsen oma `basis` (ja `grow`) sen `style:`-lohkossa voittaa
`button_width`-arvon, ja piilotettu painike luovuttaa paikkansa, jotta muut pysyvät keskellä.

## Katso myös

- [`ButtonRow` kirjastoviitteessä](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [Valintaikkunat ja ohjausobjektit](../09-dialogs-and-controls.md)
