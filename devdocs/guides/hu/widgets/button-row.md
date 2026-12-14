<!-- source: ae6b7e0dd26f -->
# ButtonRow

A párbeszédablak saját gombsora: minden gomb azonos szélességű, két cella távolságra egymástól, középre igazítva.
Egy [HorizontalLayout](horizontal-layout.md), amely elhelyezi azokat a gombokat, amelyeket a párbeszédablak
különben kézzel helyezne el.

![Párbeszédablak saját, háromgombos sorral: Replace, Skip és Cancel](../../en/widgets/shots/button-row.svg)

## A jelölőnyelvben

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

A `buttons: "none"` elhagyja a párbeszédablak saját OK és Mégse gombját; helyettük a `buttons_row` sorolja fel
ezeket, így a tabulálási sorrendben utolsóként jönnek, ahogy a párbeszédablak sajátjai jönnének.

## Pythonban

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

## Tulajdonságok

| Tulajdonság | Alapérték | Mi ez |
|---|---|---|
| `button_width` | `11` | Hány cellát kap egy gomb (kilencet a felület és a jelölők, egyet az árnyék, egyet a térköz); a `0` mindegyiket a felirata szerint méretezi. |
| `spacing` | `2` | A cellák két gomb között. |
| `justify` | `"center"` | Hol áll a sor; semmi sem nő, így a gombok középen maradnak. |

A sor két sor magas, hacsak mást nem mond. Egy gyermek saját `basis` (és `grow`) értéke a `style:` részében
erősebb a `button_width`-nél, és egy rejtett gomb feladja a helyét, hogy a többi középen maradjon.

## Lásd még

- [`ButtonRow` a könyvtári referenciában](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [Párbeszédablakok és vezérlőelemek](../09-dialogs-and-controls.md)
