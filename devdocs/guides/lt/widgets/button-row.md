<!-- source: ae6b7e0dd26f -->
# ButtonRow

Dialogo lango mygtukų eilutė: visi mygtukai vienodo pločio, du langeliai vienas nuo kito, sucentruoti.
[HorizontalLayout](horizontal-layout.md), išdėstantis mygtukus, kuriuos dialogo langas kitaip turėtų išdėstyti ranka.

![Dialogo langas su savo trijų mygtukų eilute: Replace, Skip ir Cancel](../../en/widgets/shots/button-row.svg)

## Žymėjime

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Ask what to do with a file that is already there.
OverwriteDialog(Dialog):
    modal_width: 50
    modal_height: 8
    title: "Copy"
    buttons: "none"
    buttons_row: (replace, skip, abandon)

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "readme.txt is already there."

    ButtonRow:
        anchors:
            left: 0
            right: 0
            bottom: 2
        Button:
            id: replace
            text: "~R~eplace"
            default: True
            on_click: root.close("replace")
        Button:
            id: skip
            text: "~S~kip"
            on_click: root.close("skip")
        Button:
            id: abandon
            text: "Cancel"
            on_click: root.close(None)
```

`buttons: "none"` pašalina dialogo lango OK ir Cancel; vietoj jų `buttons_row` išvardija šiuos, todėl jie eina
paskutiniai Tab tvarkoje, kaip ir paties dialogo lango mygtukai.

## Python kalba

<!-- shot: 56x10 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="none", modal_width=50, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=46, text="readme.txt is already there.")
    row = ButtonRow(parent=dialog, x=0, y=4, width=50)
    Button("~R~eplace", parent=row, default=True)
    Button("~S~kip", parent=row)
    Button("Cancel", parent=row)
    return dialog
```

## Savybės

| Savybė | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `button_width` | `11` | Kiek langelių gauna kiekvienas mygtukas (devyni paviršiui ir žymėms, vienas šešėliui, vienas tarpui); `0` kiekvieno dydį nustato pagal jo antraštę. |
| `spacing` | `2` | Langeliai tarp dviejų mygtukų. |
| `justify` | `"center"` | Kur stovi eilutė; niekas neplečiasi, todėl mygtukai lieka centre. |

Eilutė yra dviejų eilučių aukščio, nebent nurodyta kitaip. Vaiko paties `basis` (ir `grow`) jo `style:` bloke
nusveria `button_width`, o paslėptas mygtukas atiduoda savo vietą, kad kiti liktų centre.

## Taip pat žr.

- [`ButtonRow` bibliotekos žinyne](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [Dialogo langai ir valdymo elementai](../09-dialogs-and-controls.md)
