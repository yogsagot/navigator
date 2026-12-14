<!-- source: ae6b7e0dd26f -->
# ButtonRow

Vlastný rad tlačidiel dialógového okna: každé tlačidlo rovnako široké, dve bunky od seba, vycentrované.
[HorizontalLayout](horizontal-layout.md), ktorý rozmiestni tlačidlá, ktoré by dialógové okno inak rozmiestňovalo ručne.

![Dialógové okno s vlastným radom troch tlačidiel: Replace, Skip a Cancel](../../en/widgets/shots/button-row.svg)

## V značkovaní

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

`buttons: "none"` odstráni vlastné tlačidlá OK a Cancel dialógového okna; `buttons_row` namiesto nich vypíše tieto,
takže v poradí prechodu klávesom Tab prídu na rad posledné, ako by to bolo pri vlastných tlačidlách dialógu.

## V Pythone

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

## Vlastnosti

| Vlastnosť | Predvolená hodnota | Čo to je |
|---|---|---|
| `button_width` | `11` | Počet buniek pre každé tlačidlo (deväť na plochu a značky, jedna na tieň, jedna na voľné miesto); `0` určí veľkosť každého podľa jeho popisu. |
| `spacing` | `2` | Počet buniek medzi dvoma tlačidlami. |
| `justify` | `"center"` | Kde rad stojí; nič sa nezväčšuje, takže tlačidlá zostanú vycentrované. |

Rad je vysoký dva riadky, ak neurčí inak. Vlastné `basis` (a `grow`) potomka v jeho `style:` má prednosť pred
`button_width` a skryté tlačidlo uvoľní svoje miesto, aby zvyšné zostali vycentrované.

## Pozri tiež

- [`ButtonRow` v referenčnej príručke knižnice](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [Dialógové okná a ovládacie prvky](../09-dialogs-and-controls.md)
