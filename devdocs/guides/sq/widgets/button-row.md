<!-- source: ae6b7e0dd26f -->
# ButtonRow

Rreshti i butonave të vetë një kutie dialogu: çdo buton me të njëjtën gjerësi, dy qeliza larg njëri-tjetrit, në
qendër. Një [HorizontalLayout](horizontal-layout.md) që vendos butonat që përndryshe kutia e dialogut do t'i vendoste
me dorë.

![Një kuti dialogu me rreshtin e vet prej tre butonash: Replace, Skip dhe Cancel](../../en/widgets/shots/button-row.svg)

## Në shënjim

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

`buttons: "none"` heq OK dhe Anulo të vetë kutisë së dialogut; `buttons_row` liston këta në vend të tyre, që të vijnë
të fundit në radhën e Tab-it, siç do të vinin ata të kutisë.

## Në Python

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

## Vetitë

| Vetia | Parazgjedhja | Çfarë është |
|---|---|---|
| `button_width` | `11` | Qelizat që merr çdo buton (nëntë për faqen dhe shenjat, një për hijen, një për hapësirën); `0` e përmaso secilin sipas titullit të tij. |
| `spacing` | `2` | Qelizat mes dy butonave. |
| `justify` | `"center"` | Ku qëndron rreshti; asgjë nuk zgjatet, ndaj butonat mbeten në qendër. |

Rreshti është dy rreshta i lartë, përveç kur thuhet ndryshe. `basis` (dhe `grow`) i vetë një fëmije në bllokun e tij
`style:` ka përparësi mbi `button_width`, dhe një buton i fshehur e lë vendin e tij, që të tjerët të mbeten në qendër.

## Shihni edhe

- [`ButtonRow` në referencën e bibliotekës](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [Kutitë e dialogut dhe kontrollet](../09-dialogs-and-controls.md)
