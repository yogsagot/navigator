<!-- source: 150e2eb92d86 -->
# Spacer

Tomt rum: en widget, der fylder sit område med sin baggrund og intet andet. I et layout tager den den plads, der er
tilbage, og skubber sine naboer fra hinanden. Her holder den *Help* til venstre i en række knapper og *OK* og
*Cancel* til højre.

![En dialogboks, hvis knapper står adskilt: Help til venstre, OK og Cancel til højre](../../en/widgets/shots/spacer.svg)

## I markup

Knapperne beder om deres bredde (`basis`) og ingen andel af resten (`grow: 0`); spaceren siger intet, så den vokser.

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

## Egenskaber

Ingen af dens egne. Den tegnes i sin beregnede stils baggrund, så en regel i et stylesheet eller en `inline_style`
kan farve den; i et layout tager den de hints `basis` og `grow`, som ethvert barn tager (`grow` er 1, medmindre den
siger andet).

`Spacer` er skrevet i Python alene: en almindelig underklasse af `Widget` med en `render`, uden markup-halvdel. Den
er det mindste eksempel på en komponent, der kun er Python.

## Se også

- [`Spacer` i biblioteksreferencen](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [Komponenter](../08-components.md)
