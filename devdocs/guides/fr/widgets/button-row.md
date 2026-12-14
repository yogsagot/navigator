<!-- source: ae6b7e0dd26f -->
# ButtonRow

La propre rangée de boutons d'une boîte de dialogue : tous les boutons d'une même largeur, à deux cellules d'écart,
centrés. Un [HorizontalLayout](horizontal-layout.md) qui place les boutons qu'une boîte de dialogue placerait sinon à
la main.

![Une boîte de dialogue avec sa propre rangée de trois boutons : Replace, Skip et Cancel](../../en/widgets/shots/button-row.svg)

## En balisage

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

`buttons: "none"` retire les OK et Annuler propres à la boîte de dialogue ; `buttons_row` liste ceux-ci à leur place,
si bien qu'ils viennent en dernier dans l'ordre de tabulation, comme le feraient ceux de la boîte de dialogue.

## En Python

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

## Propriétés

| Propriété | Valeur par défaut | Ce que c'est |
|---|---|---|
| `button_width` | `11` | Les cellules que reçoit chaque bouton (neuf pour la face et les marqueurs, une pour l'ombre, une d'air) ; `0` dimensionne chacun selon sa légende. |
| `spacing` | `2` | Les cellules entre deux boutons. |
| `justify` | `"center"` | Où se place la rangée ; rien ne s'agrandit, donc les boutons restent centrés. |

La rangée fait deux lignes de haut, sauf indication contraire. La propre `basis` (et `grow`) d'un enfant dans son
`style:` l'emporte sur `button_width`, et un bouton caché cède sa place pour que les autres restent centrés.

## Voir aussi

- [`ButtonRow` dans la référence de la bibliothèque](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [Boîtes de dialogue et contrôles](../09-dialogs-and-controls.md)
