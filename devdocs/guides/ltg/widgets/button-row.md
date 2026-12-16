<!-- source: ae6b7e0dd26f -->
# ButtonRow

Dialoga pošys pogu rinda: vysys pogys vīnā plotumā, divys šyunys vīna nu ūtrys, centrā. [HorizontalLayout](horizontal-layout.md),
kas izkuortoj pogys, kurys dialogam cytaiž byutu juoliek ar rūku.

![Dialogs ar sovu treju pogu rindu: Replace, Skip i Cancel](../../en/widgets/shots/button-row.svg)

## Īzeimēšonā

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

`buttons: "none"` nūjam dialoga pošys pogys OK i Atceļt; `buttons_row` taiņ vītā uzskaita ituos, tuopēc juos tabulacejis
seceibā ir pādejuos, kai byutu dialoga pošys.

## Python kodā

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

## Eipašeibys

| Eipašeiba | Nūklusiejums | Kas tys ir |
|---|---|---|
| `button_width` | `11` | Šyunys, kurys dabuj kotra poga (deveņi pogai i zeimem, vīna ānai, vīna gaisam); `0` kotrai dūd lelumu piec juos paraksta. |
| `spacing` | `2` | Šyunys storp divom pogom. |
| `justify` | `"center"` | Kur rinda stuov; nikas naaug, tuopēc pogys palīk centrā. |

Rinda ir divu rindu augsta, ka jei nasoka cytaiž. Bārna paša `basis` (i `grow`) juo `style:` ir svareiguoks par
`button_width`, i nūslāpta poga atsasoka nu sovys vītys, tuopēc puorejuos palīk centrā.

## Verīs ari

- [`ButtonRow` bibliotekys rūkysgruomotā](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [Dialogi i vadeiklys](../09-dialogs-and-controls.md)
