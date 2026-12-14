<!-- source: ae6b7e0dd26f -->
# ButtonRow

Dialoga paša pogu rinda: visas pogas viena platuma, divu šūnu attālumā, centrētas. [HorizontalLayout](horizontal-layout.md),
kas izvieto pogas, kuras dialogs citādi izvietotu ar roku.

![Dialogs ar savu trīs pogu rindu: Aizstāt, Izlaist un Atcelt](../../en/widgets/shots/button-row.svg)

## Iezīmēšanā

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

`buttons: "none"` atmet dialoga paša pogas OK un Atcelt; `buttons_row` to vietā uzskaita šīs, tāpēc tās tabulēšanas
secībā nāk pēdējās, kā nāktu dialoga paša pogas.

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

## Īpašības

| Īpašība | Noklusējums | Kas tā ir |
|---|---|---|
| `button_width` | `11` | Šūnas, ko saņem katra poga (deviņas virsmai un marķieriem, viena ēnai, viena atstarpei); `0` katrai piešķir izmēru pēc tās paraksta. |
| `spacing` | `2` | Šūnas starp divām pogām. |
| `justify` | `"center"` | Kur rinda stāv; nekas neaug, tāpēc pogas paliek centrētas. |

Rinda ir divas rindas augsta, ja vien tā nenosaka citādi. Bērna paša `basis` (un `grow`) tā `style:` ir pārāki par
`button_width`, un paslēpta poga atdod savu vietu, lai pārējās paliktu centrētas.

## Skatīt arī

- [`ButtonRow` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [Dialogi un vadīklas](../09-dialogs-and-controls.md)
