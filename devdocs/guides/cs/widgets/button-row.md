<!-- source: ae6b7e0dd26f -->
# ButtonRow

Vlastní řada tlačítek dialogového okna: všechna tlačítka stejně široká, dvě buňky od sebe, vystředěná.
[HorizontalLayout](horizontal-layout.md), který rozmístí tlačítka, jež by dialogové okno jinak rozmisťovalo ručně.

![Dialogové okno s vlastní řadou tří tlačítek: Replace, Skip a Cancel](../../en/widgets/shots/button-row.svg)

## Ve značkování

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

`buttons: "none"` odstraní vlastní tlačítka OK a Cancel dialogového okna; `buttons_row` místo nich uvádí tato, takže
v pořadí tabulátoru přijdou na řadu poslední, jako by to byla jeho vlastní.

## V Pythonu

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

## Vlastnosti

| Vlastnost | Výchozí | Co to je |
|---|---|---|
| `button_width` | `11` | Kolik buněk dostane každé tlačítko (devět na plochu a značky, jednu na stín, jednu na volné místo); `0` určí velikost každého podle jeho popisku. |
| `spacing` | `2` | Buňky mezi dvěma tlačítky. |
| `justify` | `"center"` | Kde řada stojí; nic se neroztahuje, takže tlačítka zůstanou vystředěná. |

Řada je vysoká dva řádky, pokud neuvádí jinak. Vlastní `basis` (a `grow`) potomka v jeho `style:` má přednost před
`button_width` a skryté tlačítko uvolní své místo, aby ostatní zůstala vystředěná.

## Viz také

- [`ButtonRow` v referenční příručce knihovny](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [Dialogová okna a ovládací prvky](../09-dialogs-and-controls.md)
