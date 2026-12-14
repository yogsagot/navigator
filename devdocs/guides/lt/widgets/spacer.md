<!-- source: 150e2eb92d86 -->
# Spacer

Tuščia vieta: valdiklis, kuris savo plotą užpildo fonu ir niekuo daugiau. Išdėstyme jis užima likusią vietą ir
atstumia kaimynus vienas nuo kito. Čia jis mygtukų eilutėje laiko *Help* kairėje, o *OK* ir *Cancel* – dešinėje.

![Dialogo langas, kurio mygtukai stovi atskirai: Help kairėje, OK ir Cancel dešinėje](../../en/widgets/shots/spacer.svg)

## Žymėjime

Mygtukai prašo savo pločio (`basis`) ir jokios likusios vietos dalies (`grow: 0`); tarpiklis nieko nenurodo, todėl
plečiasi.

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

## Python kalba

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

## Savybės

Savų neturi. Jis piešiamas savo galutinio stiliaus fonu, todėl jį nuspalvinti gali stilių lapo taisyklė arba
`inline_style`; išdėstyme jis priima užuominas `basis` ir `grow`, kaip ir bet kuris vaikas (`grow` yra 1, nebent
nurodyta kitaip).

`Spacer` parašytas tik Python kalba: įprastas `Widget` poklasis su `render`, be žymėjimo pusės. Tai mažiausias
komponento, kuris yra tik Python, pavyzdys.

## Taip pat žr.

- [`Spacer` bibliotekos žinyne](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [Komponentai](../08-components.md)
