<!-- source: 150e2eb92d86 -->
# Spacer

Tomrom: en widget som fyller området sitt med bakgrunnen sin og ingenting annet. I et oppsett tar den plassen som er
igjen, og skyver naboene fra hverandre. Her holder den *Help* til venstre i en rad knapper og *OK* og *Cancel* til
høyre.

![En dialogboks der knappene står fra hverandre: Help til venstre, OK og Cancel til høyre](../../en/widgets/shots/spacer.svg)

## I markering

Knappene ber om bredden sin (`basis`) og ingen andel av resten (`grow: 0`); avstandsstykket sier ingenting, så det
vokser.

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

Ingen egne. Den tegnes i bakgrunnen til den oppløste stilen sin, så en regel i et stilark eller en `inline_style` kan
farge den; i et oppsett tar den hintene `basis` og `grow` som ethvert barn tar (`grow` er 1 med mindre den sier noe
annet).

`Spacer` er skrevet i Python alene: en vanlig `Widget`-underklasse med en `render`, uten markeringshalvdel. Den er
det minste eksempelet på en komponent som bare er Python.

## Se også

- [`Spacer` i bibliotekreferansen](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [Komponenter](../08-components.md)
