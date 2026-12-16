<!-- source: 150e2eb92d86 -->
# Spacer

Leku hutsa: bere eremua bere atzeko planoarekin betetzen duen eta besterik ez duen widgeta. Antolamendu batean
geratzen den lekua hartzen du, bere auzokideak elkarrengandik urrunduz. Hemen *Help* botoi-errenkada baten ezkerrean
mantentzen du, eta *OK* eta *Cancel* eskuinean.

![Botoiak elkarrengandik bereizita dituen elkarrizketa-koadroa: Help ezkerrean, OK eta Cancel eskuinean](../../en/widgets/shots/spacer.svg)

## Markaketan

Botoiek beren zabalera eskatzen dute (`basis`) eta gainerakoaren zatirik ez (`grow: 0`); betegarriak ez du ezer
esaten, eta, beraz, hazi egiten da.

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

## Pythonen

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

## Propietateak

Ez du bere propietaterik. Bere estilo ebatziaren atzeko planoarekin margotzen da; beraz, estilo-orriko arau batek edo
`inline_style` batek koloreztatu dezake; antolamendu batean edozein haurrek hartzen dituen `basis` eta `grow`
aholkuak hartzen ditu (`grow` 1 da, besterik adierazten ez badu).

`Spacer` Python hutsean idatzita dago: `render` bat duen `Widget` azpiklase arrunt bat, markaketa-erdirik gabea.
Python soilik den osagai baten adibiderik txikiena da.

## Ikusi hauek ere

- [`Spacer` liburutegiaren erreferentzian](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [Osagaiak](../08-components.md)
