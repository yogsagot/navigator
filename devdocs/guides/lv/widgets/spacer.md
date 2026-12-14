<!-- source: 150e2eb92d86 -->
# Spacer

Tukša vieta: logrīks, kas aizpilda savu laukumu ar savu fonu un neko citu. Izkārtojumā tas aizņem atlikušo vietu,
atstumjot kaimiņus vienu no otra. Šeit tas pogu rindā notur *Help* kreisajā pusē un *OK* un *Cancel* labajā pusē.

![Dialogs, kura pogas stāv atstatus: Help kreisajā pusē, OK un Cancel labajā](../../en/widgets/shots/spacer.svg)

## Iezīmēšanā

Pogas prasa savu platumu (`basis`) un nekādu daļu no atlikušā (`grow: 0`); starplikas logrīks neko nesaka, tāpēc tas
aug.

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

## Python kodā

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

## Īpašības

Savu nav. To zīmē tā izrēķinātā stila fonā, tāpēc stila lapas likums vai `inline_style` to var iekrāsot;
izkārtojumā tas pieņem norādes `basis` un `grow`, ko pieņem jebkurš bērns (`grow` ir 1, ja vien tas nenosaka citādi).

`Spacer` ir rakstīts tikai Python valodā: parasta `Widget` apakšklase ar `render`, bez iezīmēšanas puses. Tas ir
mazākais piemērs komponentam, kas ir tikai Python.

## Skatīt arī

- [`Spacer` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [Komponenti](../08-components.md)
