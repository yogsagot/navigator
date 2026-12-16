<!-- source: ae6b7e0dd26f -->
# ButtonRow

Қатори тугмаҳои худи равзанаи гуфтугӯ: ҳамаи тугмаҳо як хел паҳно, дар фосилаи ду ҳуҷайра аз якдигар, дар марказ.
[HorizontalLayout](horizontal-layout.md)-е, ки тугмаҳоеро ҷойгир мекунад, ки дар акси ҳол равзанаи гуфтугӯ онҳоро
дастӣ ҷойгир мекард.

![Равзанаи гуфтугӯ бо қатори худии се тугма: Replace, Skip ва Cancel](../../en/widgets/shots/button-row.svg)

## Дар нишонагузорӣ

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

`buttons: "none"` тугмаҳои худии равзанаи гуфтугӯ, OK ва Бекорро, хориҷ мекунад; `buttons_row` ба ҷои онҳо инҳоро
номбар мекунад, то онҳо дар тартиби Tab дар охир оянд, чунон ки тугмаҳои худи равзана меомаданд.

## Дар Python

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

## Хосиятҳо

| Хосият | Пешфарз | Чист |
|---|---|---|
| `button_width` | `11` | Ҳуҷайраҳое, ки ҳар тугма мегирад (нӯҳто барои рӯи тугма ва аломатҳо, яке барои соя, яке барои фосила); `0` андозаи ҳар тугмаро аз рӯи навиштаҷоташ муайян мекунад. |
| `spacing` | `2` | Ҳуҷайраҳои байни ду тугма. |
| `justify` | `"center"` | Қатор дар куҷо меистад; ҳеҷ чиз калон намешавад, бинобар ин тугмаҳо дар марказ мемонанд. |

Баландии қатор ду сатр аст, агар худаш дигар нагӯяд. `basis` (ва `grow`)-и худи фарзанд дар `style:`-и он аз
`button_width` бартарӣ дорад, ва тугмаи пинҳон ҷои худро медиҳад, то тугмаҳои боқимонда дар марказ монанд.

## Инчунин нигаред

- [`ButtonRow` дар маълумотномаи китобхона](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [Равзанаҳои гуфтугӯ ва унсурҳои идоракунӣ](../09-dialogs-and-controls.md)
