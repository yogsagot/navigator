<!-- source: ae6b7e0dd26f -->
# ButtonRow

Elkarrizketa-koadroaren beraren botoi-errenkada: botoi guztiak zabalera berekoak, bi gelaxkako tartearekin, erdiratuta.
Elkarrizketa-koadroak bestela eskuz kokatuko lituzkeen botoiak kokatzen dituen [HorizontalLayout](horizontal-layout.md)
bat da.

![Hiru botoiko errenkada propioa duen elkarrizketa-koadroa: Replace, Skip eta Cancel](../../en/widgets/shots/button-row.svg)

## Markaketan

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

`buttons: "none"` propietateak elkarrizketa-koadroaren beraren OK eta Cancel botoiak kentzen ditu; `buttons_row`
propietateak hauek zerrendatzen ditu horien ordez, eta, beraz, tabulazio-ordenaren azkenak dira, elkarrizketa-koadroaren
beraren botoiak liratekeen bezala.

## Pythonen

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

## Propietateak

| Propietatea | Lehenetsia | Zer den |
|---|---|---|
| `button_width` | `11` | Botoi bakoitzak jasotzen dituen gelaxkak (bederatzi aurpegirako eta markatzaileetarako, bat itzalerako, bat airerako); `0` balioak botoi bakoitza bere etiketaren arabera neurtzen du. |
| `spacing` | `2` | Bi botoiren arteko gelaxkak. |
| `justify` | `"center"` | Errenkada non kokatzen den; ezer ez da hazten, eta, beraz, botoiak erdiratuta geratzen dira. |

Errenkadak bi errenkadako altuera du, besterik adierazten ez badu. Haur batek bere `style:` blokean duen `basis`
(eta `grow`) propietateak `button_width` propietatearen gainetik nagusitzen dira, eta ezkutuko botoi batek bere tokia
uzten du, gainerakoak erdiratuta gera daitezen.

## Ikusi hauek ere

- [`ButtonRow` liburutegiaren erreferentzian](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [Elkarrizketa-koadroak eta kontrolak](../09-dialogs-and-controls.md)
