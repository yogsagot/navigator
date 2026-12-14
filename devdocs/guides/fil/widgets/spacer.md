<!-- source: 150e2eb92d86 -->
# Spacer

Bakanteng espasyo: widget na pinupuno ang lugar nito ng background nito at wala nang iba. Sa isang layout, kinukuha
nito ang natitirang espasyo, at itinutulak palayo sa isa't isa ang mga katabi nito. Dito, pinananatili nito ang *Help*
sa kaliwa ng isang hilera ng mga button at ang *OK* at *Cancel* sa kanan.

![Dialog box na magkakahiwalay ang mga button: Help sa kaliwa, OK at Cancel sa kanan](../../en/widgets/shots/spacer.svg)

## Sa markup

Hinihingi ng mga button ang lapad nila (`basis`) at walang bahagi sa natitira (`grow: 0`); walang sinasabi ang
spacer, kaya lumalaki ito.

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

## Sa Python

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

## Mga property

Walang sarili. Iginuguhit ito sa background ng resolved na style nito, kaya makukulayan ito ng isang rule ng
stylesheet o ng `inline_style`; sa isang layout, tinatanggap nito ang mga hint na `basis` at `grow` na tinatanggap ng
anumang child (1 ang `grow` maliban kung iba ang sinasabi nito).

Sa Python lamang isinulat ang `Spacer`: isang karaniwang subclass ng `Widget` na may `render`, walang kalahating
markup. Ito ang pinakamaliit na halimbawa ng component na Python lamang.

## Tingnan din

- [`Spacer` sa sanggunian ng library](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [Mga component](../08-components.md)
