<!-- source: ae6b7e0dd26f -->
# ButtonRow

Сопствениот ред копчиња на дијалогот: секое копче со иста ширина, две ќелии едно од друго, центрирани. Тоа е [HorizontalLayout](horizontal-layout.md) што ги поставува копчињата што дијалогот инаку би ги поставувал рачно.

![Дијалог со свој ред од три копчиња: Replace, Skip и Cancel](../../en/widgets/shots/button-row.svg)

## Во јазикот за означување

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

`buttons: "none"` ги отстранува сопствените OK и *Откажи* на дијалогот; `buttons_row` ги наведува овие наместо нив, па тие доаѓаат последни во редоследот со Tab, како што би дошле сопствените копчиња на дијалогот.

## Во Python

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

## Својства

| Својство | Основно | Што е |
|---|---|---|
| `button_width` | `11` | Ќелиите што ги добива секое копче (девет за лицето и ознаките, една за сенката, една празна); `0` ја одредува големината на секое според неговиот натпис. |
| `spacing` | `2` | Ќелиите меѓу две копчиња. |
| `justify` | `"center"` | Каде стои редот; ништо не расте, па копчињата остануваат центрирани. |

Редот е висок два реда, освен ако не е речено поинаку. Сопствените `basis` (и `grow`) на детето во неговиот `style:` имаат предност пред `button_width`, а скриеното копче се откажува од своето место, за останатите да останат центрирани.

## Видете исто така

- [`ButtonRow` во референцата за библиотеката](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [Дијалози и контроли](../09-dialogs-and-controls.md)
