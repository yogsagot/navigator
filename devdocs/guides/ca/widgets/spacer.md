<!-- source: 150e2eb92d86 -->
# Spacer

Espai buit: un giny que omple la seva àrea amb el fons i res més. En una disposició ocupa l'espai que queda i separa
els seus veïns. Aquí manté *Help* a l'esquerra d'una fila de botons i *OK* i *Cancel* a la dreta.

![Un diàleg amb els botons separats: Help a l'esquerra, OK i Cancel a la dreta](../../en/widgets/shots/spacer.svg)

## En marcatge

Els botons demanen la seva amplada (`basis`) i cap part de la resta (`grow: 0`); l'espaiador no diu res, així que
creix.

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

## En Python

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

## Propietats

Cap de pròpia. Es pinta amb el fons del seu estil resolt, de manera que una regla del full d'estils o un `inline_style`
el poden acolorir; en una disposició pren les indicacions `basis` i `grow` que pren qualsevol fill (`grow` val 1 tret
que digui el contrari).

`Spacer` està escrit només en Python: una subclasse ordinària de `Widget` amb un `render`, sense meitat de marcatge. És
l'exemple més petit d'un component que només és Python.

## Vegeu també

- [`Spacer` a la referència de la biblioteca](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [Components](../08-components.md)
