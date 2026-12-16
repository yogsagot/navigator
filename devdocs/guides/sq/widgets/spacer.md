<!-- source: 150e2eb92d86 -->
# Spacer

Hapësirë bosh: një widget që e mbush zonën e tij me sfondin dhe asgjë tjetër. Në një paraqitje zë hapësirën që mbetet,
duke i shtyrë fqinjët larg njëri-tjetrit. Këtu e mban *Help* në të majtë të një rreshti butonash dhe *OK* e *Cancel*
në të djathtë.

![Një kuti dialogu me butona larg njëri-tjetrit: Help në të majtë, OK dhe Cancel në të djathtë](../../en/widgets/shots/spacer.svg)

## Në shënjim

Butonat kërkojnë gjerësinë e tyre (`basis`) dhe asnjë pjesë nga ajo që mbetet (`grow: 0`); mbushësi i hapësirës nuk
thotë asgjë, ndaj zgjatet.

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

## Në Python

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

## Vetitë

Asnjë të vetën. Vizatohet me sfondin e stilit të tij të zgjidhur, ndaj një rregull i fletës së stilit ose një
`inline_style` mund ta ngjyrosë; në një paraqitje merr udhëzimet `basis` dhe `grow` që merr çdo fëmijë (`grow` është 1,
përveç kur thuhet ndryshe).

`Spacer` është shkruar vetëm në Python: një nënklasë e zakonshme e `Widget` me një `render`, pa gjysmë në shënjim.
Është shembulli më i vogël i një komponenti që është vetëm Python.

## Shihni edhe

- [`Spacer` në referencën e bibliotekës](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [Komponentët](../08-components.md)
