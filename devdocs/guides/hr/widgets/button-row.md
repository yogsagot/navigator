<!-- source: ae6b7e0dd26f -->
# ButtonRow

Vlastiti redak gumba dijaloškog okvira: svaki gumb iste širine, dvije ćelije razmaka, centrirani. [HorizontalLayout](horizontal-layout.md) koji smješta gumbe koje bi dijaloški okvir inače smještao ručno.

![Dijaloški okvir s vlastitim retkom od tri gumba: Replace, Skip i Cancel](../../en/widgets/shots/button-row.svg)

## U označavanju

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

`buttons: "none"` uklanja vlastite gumbe OK i Cancel dijaloškog okvira; `buttons_row` umjesto njih navodi ove, pa dolaze posljednji u redoslijedu tabulatora, kao što bi i vlastiti gumbi dijaloškog okvira.

## U Pythonu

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

## Svojstva

| Svojstvo | Zadano | Što je |
|---|---|---|
| `button_width` | `11` | Ćelije koje dobiva svaki gumb (devet za lice i oznake, jedna za sjenu, jedna za razmak); `0` određuje veličinu svakoga prema njegovu natpisu. |
| `spacing` | `2` | Ćelije između dvaju gumba. |
| `justify` | `"center"` | Gdje redak stoji; ništa ne raste, pa gumbi ostaju centrirani. |

Redak je visok dva retka ako ne kaže drukčije. Djetetov vlastiti `basis` (i `grow`) u njegovu bloku `style:` ima prednost pred `button_width`, a skriveni gumb prepušta svoje mjesto kako bi preostali ostali centrirani.

## Vidi također

- [`ButtonRow` u referentnom priručniku knjižnice](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [Dijaloški okviri i kontrole](../09-dialogs-and-controls.md)
