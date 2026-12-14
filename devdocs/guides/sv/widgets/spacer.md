<!-- source: 150e2eb92d86 -->
# Spacer

Tomt utrymme: en widget som fyller sin yta med sin bakgrund och ingenting annat. I en layout tar den det utrymme som
blir över och trycker isär sina grannar. Här håller den *Help* till vänster i en rad knappar och *OK* och *Cancel*
till höger.

![En dialogruta vars knappar står isär: Help till vänster, OK och Cancel till höger](../../en/widgets/shots/spacer.svg)

## I märkspråket

Knapparna ber om sin bredd (`basis`) och ingen andel av resten (`grow: 0`); utfyllnaden säger ingenting, så den
växer.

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

## I Python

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

## Egenskaper

Inga egna. Den ritas med bakgrunden från sin färdigberäknade stil, så en regel i en formatmall eller en `inline_style`
kan färga den; i en layout tar den emot de tips `basis` och `grow` som alla barn tar emot (`grow` är 1 om den inte
säger något annat).

`Spacer` är skriven enbart i Python: en vanlig underklass till `Widget` med en `render`, utan märkningshalva. Den är
det minsta exemplet på en komponent som bara är Python.

## Se även

- [`Spacer` i biblioteksreferensen](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [Komponenter](../08-components.md)
