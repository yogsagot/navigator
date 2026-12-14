<!-- source: ae6b7e0dd26f -->
# ButtonRow

La fila de botons pròpia d'un diàleg: tots els botons de la mateixa amplada, a dues cel·les l'un de l'altre, centrats.
Una [HorizontalLayout](horizontal-layout.md) que col·loca els botons que, si no, un diàleg hauria de col·locar a mà.

![Un diàleg amb la seva pròpia fila de tres botons: Replace, Skip i Cancel](../../en/widgets/shots/button-row.svg)

## En marcatge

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

`buttons: "none"` treu els botons OK i Cancel·la propis del diàleg; `buttons_row` llista aquests en lloc seu, de manera
que van al final de l'ordre de tabulació com hi anirien els del diàleg.

## En Python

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

## Propietats

| Propietat | Per defecte | Què és |
|---|---|---|
| `button_width` | `11` | Les cel·les que rep cada botó (nou de cara i marcadors, una d'ombra, una d'aire); `0` dimensiona cadascun segons el seu rètol. |
| `spacing` | `2` | Les cel·les entre dos botons. |
| `justify` | `"center"` | On se situa la fila; res no creix, de manera que els botons queden centrats. |

La fila té dues files d'alçada tret que digui el contrari. La `basis` (i el `grow`) propis d'un fill al seu `style:`
s'imposen a `button_width`, i un botó amagat cedeix el seu lloc perquè la resta quedi centrada.

## Vegeu també

- [`ButtonRow` a la referència de la biblioteca](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [Quadres de diàleg i controls](../09-dialogs-and-controls.md)
