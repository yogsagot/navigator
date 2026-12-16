<!-- source: c5da391243bf -->
# InputLine

Адзін радок тэксту, які можна рэдагаваць, з тэкставым курсорам: `TInputLine` з Turbo Vision. Звычайна ён стаіць у
дыялогу, часта ўнутры [Field](field.md), які дадае подпіс і кнопку гісторыі.

![Радок уводу ў дыялогу з тэкстам «readme.txt»](../../en/widgets/shots/input-line.svg)

## У разметцы

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask for a new name.
RenameDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Rename"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~N~ew name"
        link: new_name

    InputLine:
        id: new_name
        x: 13
        y: 2
        anchors:
            right: 2
        max_length: 255
```

`value` задаецца пачатковым значэннем, а не прывязваецца: віджэт прысвойвае яго пры кожным націсканні клавішы.
Пачатковы тэкст задавайце з Python (`dialog.new_name.value = "readme.txt"`) або ключавым аргументам канструктара.

## У Python

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Rename", modal_width=40, modal_height=8)
    name = InputLine(parent=dialog, x=13, y=2, width=25, value="readme.txt", max_length=255)
    Label(parent=dialog, x=2, y=2, width=10, text="~N~ew name", link=name)
    return dialog
```

Чытайце тэкст з `accept()` або пасля таго, як дыялог адкажа: `name.value`.

## Уласцівасці

| Уласцівасць | Па змаўчанні | Што гэта |
|---|---|---|
| `value` | `""` | Тэкст. Задаецца пачатковым значэннем, ніколі не прывязваецца. |
| `max_length` | `0` | Найбольшая даўжыня тэксту, якую ён прымае; `0` — без абмежавання. |
| `password` | `False` | Паказвае кожны сімвал як `*` і нічога з яго не капіюе. |

## Клавішы

| Клавіша | Што яна робіць |
|---|---|
| Left, Right, Home, End | Перамяшчаюць тэкставы курсор; Ctrl+Left/Right — па словах; з Shift — вылучаюць |
| Backspace, Delete | Выдаляюць сімвал або вылучанае |
| Ctrl+Insert, Ctrl+C | Капіююць вылучанае |
| Shift+Insert, Ctrl+V | Устаўляюць |
| Down | Разгортвае гісторыю, калі ў радка яна ёсць |

Націсканне кнопкі мышы ставіць тэкставы курсор пад паказальнік, перацягванне вылучае, а падвойная пстрычка вылучае
слова.

## Глядзіце таксама

- [`InputLine` у даведніку па бібліятэцы](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [Дыялогі і элементы кіравання](../09-dialogs-and-controls.md)
