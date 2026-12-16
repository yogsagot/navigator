<!-- source: ae6b7e0dd26f -->
# ButtonRow

Eigin hnapparöð svarglugga: allir hnappar jafnbreiðir, tvö hólf á milli, miðjaðir. [HorizontalLayout](horizontal-layout.md) sem raðar hnöppunum sem svargluggi myndi annars raða í höndunum.

![Svargluggi með eigin röð þriggja hnappa: Replace, Skip og Cancel](../../en/widgets/shots/button-row.svg)

## Í ívafi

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

`buttons: "none"` fellir niður eigin OK- og Cancel-hnappa svargluggans; `buttons_row` telur þessa upp í staðinn, svo að þeir koma síðastir í Tab-röðinni eins og eigin hnappar svargluggans myndu gera.

## Í Python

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

## Eiginleikar

| Eiginleiki | Sjálfgefið | Hvað hann er |
|---|---|---|
| `button_width` | `11` | Hólfin sem hver hnappur fær (níu fyrir flöt og merki, eitt fyrir skugga, eitt fyrir loft); `0` stærðar hvern eftir yfirskrift hans. |
| `spacing` | `2` | Hólfin á milli tveggja hnappa. |
| `justify` | `"center"` | Hvar röðin stendur; ekkert vex, svo að hnapparnir haldast miðjaðir. |

Röðin er tvær línur á hæð nema hún segi annað. Eigið `basis` (og `grow`) barns í `style:` þess hefur forgang fram yfir `button_width`, og falinn hnappur gefur eftir sæti sitt svo að hinir haldist miðjaðir.

## Sjá einnig

- [`ButtonRow` í uppflettiriti forritasafns](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [Svargluggar og stýringar](../09-dialogs-and-controls.md)
