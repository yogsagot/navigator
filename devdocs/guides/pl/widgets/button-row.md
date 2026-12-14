<!-- source: ae6b7e0dd26f -->
# ButtonRow

Własny rząd przycisków okna dialogowego: każdy przycisk tej samej szerokości, dwie komórki od siebie, wyśrodkowane.
[HorizontalLayout](horizontal-layout.md), który rozmieszcza przyciski, jakie okno dialogowe musiałoby inaczej
rozmieszczać ręcznie.

![Okno dialogowe z własnym rzędem trzech przycisków: Replace, Skip i Cancel](../../en/widgets/shots/button-row.svg)

## W znacznikach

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

`buttons: "none"` usuwa własne przyciski OK i Cancel okna dialogowego; `buttons_row` wylicza w ich miejsce te, więc
są ostatnie w kolejności Tab, tak jak byłyby własne przyciski okna.

## W Pythonie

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

## Właściwości

| Właściwość | Domyślnie | Co to jest |
|---|---|---|
| `button_width` | `11` | Komórki, które dostaje każdy przycisk (dziewięć na lico i znaczniki, jedna na cień, jedna odstępu); `0` dopasowuje każdy do jego podpisu. |
| `spacing` | `2` | Komórki między dwoma przyciskami. |
| `justify` | `"center"` | Gdzie stoi rząd; nic nie rośnie, więc przyciski zostają wyśrodkowane. |

Rząd ma dwa wiersze wysokości, chyba że stanowi inaczej. Własne `basis` (i `grow`) dziecka w jego `style:` wygrywa z
`button_width`, a ukryty przycisk oddaje swoje miejsce, żeby pozostałe zostały wyśrodkowane.

## Zobacz też

- [`ButtonRow` w dokumentacji biblioteki](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [Okna dialogowe i kontrolki](../09-dialogs-and-controls.md)
