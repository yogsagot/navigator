<!-- source: ae6b7e0dd26f -->
# ButtonRow

Уласны рад кнопак дыялогу: усе кнопкі аднолькавай шырыні, на адлегласці дзвюх клетак адна ад адной, выраўнаваныя па
цэнтры. Гэта [HorizontalLayout](horizontal-layout.md), які размяшчае кнопкі, што дыялогу інакш прыйшлося б
размяшчаць уручную.

![Дыялог з уласным радам з трох кнопак: Replace, Skip і Cancel](../../en/widgets/shots/button-row.svg)

## У разметцы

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

`buttons: "none"` прыбірае ўласныя кнопкі дыялогу OK і Cancel; замест іх `buttons_row` пералічвае гэтыя, таму яны
ідуць апошнімі ў парадку абыходу па Tab, як ішлі б уласныя кнопкі дыялогу.

## У Python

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

## Уласцівасці

| Уласцівасць | Па змаўчанні | Што гэта |
|---|---|---|
| `button_width` | `11` | Колькі клетак атрымлівае кожная кнопка (дзевяць на паверхню і маркеры, адна на цень, адна на прамежак); `0` задае кожнай памер па яе подпісе. |
| `spacing` | `2` | Колькі клетак паміж дзвюма кнопкамі. |
| `justify` | `"center"` | Дзе стаіць рад; нічога не расце, таму кнопкі застаюцца па цэнтры. |

Рад мае вышыню ў два радкі, калі не сказана іначай. Уласныя `basis` (і `grow`) даччынага віджэта ў яго `style:`
пераважаюць `button_width`, а схаваная кнопка аддае сваё месца, каб астатнія заставаліся па цэнтры.

## Глядзіце таксама

- [`ButtonRow` у даведніку па бібліятэцы](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [Дыялогі і элементы кіравання](../09-dialogs-and-controls.md)
