<!-- source: 150e2eb92d86 -->
# Spacer

Tühi ruum: vidin, mis täidab oma ala oma taustaga ja mitte millegi muuga. Paigutuses võtab see ülejäänud ruumi ja
lükkab oma naabrid lahku. Siin hoiab see nuppude reas *Help* vasakul ning *OK* ja *Cancel* paremal.

![Dialoogiaken, mille nupud seisavad eraldi: Help vasakul, OK ja Cancel paremal](../../en/widgets/shots/spacer.svg)

## Märgistuses

Nupud küsivad oma laiust (`basis`) ega mingit osa ülejäänust (`grow: 0`); vahetäide ei ütle midagi, nii et see
kasvab.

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

## Pythonis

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

## Omadused

Omaenda omadusi pole. See joonistatakse oma lahendatud stiili taustaga, nii et stiililehe reegel või `inline_style`
saab seda värvida; paigutuses võtab see vihjeid `basis` ja `grow` nagu iga laps (`grow` on 1, kui see ise teisiti ei
ütle).

`Spacer` on kirjutatud ainult Pythonis: tavaline `Widget`-i alamklass meetodiga `render`, ilma märgistuse pooleta. See
on väikseim näide komponendist, mis on ainult Python.

## Vaata ka

- [`Spacer` teegi teatmikus](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [Komponendid](../08-components.md)
