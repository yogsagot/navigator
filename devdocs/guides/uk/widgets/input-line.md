<!-- source: c5da391243bf -->
# InputLine

Один рядок тексту, який можна редагувати, із курсором введення: `TInputLine` із Turbo Vision. Зазвичай він стоїть у
діалозі, часто всередині [Field](field.md), який додає надпис і кнопку історії.

![Рядок введення в діалозі зі значенням «readme.txt»](../../en/widgets/shots/input-line.svg)

## У розмітці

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

`value` задається початковим значенням, ніколи не прив'язується: віджет присвоює його за кожного натискання клавіші.
Дайте початковий текст із Python (`dialog.new_name.value = "readme.txt"`) або як ключовий аргумент конструктора.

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

Прочитайте текст назад в `accept()` або після того, як діалог дасть відповідь: `name.value`.

## Властивості

| Властивість | Типово | Що це |
|---|---|---|
| `value` | `""` | Текст. Задається початковим значенням, ніколи не прив'язується. |
| `max_length` | `0` | Найдовший текст, який він приймає; `0` -- без обмеження. |
| `password` | `False` | Показує кожен символ як `*` і нічого з нього не копіює. |

## Клавіші

| Клавіша | Що робить |
|---|---|
| Left, Right, Home, End | Переміщують курсор введення; Ctrl+Left/Right -- на слово; із Shift -- виділяють |
| Backspace, Delete | Видаляють символ або виділення |
| Ctrl+Insert, Ctrl+C | Копіюють виділення |
| Shift+Insert, Ctrl+V | Вставляють |
| Down | Розгортає історію, якщо рядок її має |

Натискання кнопки миші ставить курсор введення під вказівник, перетягування виділяє, а подвійне клацання виділяє
слово.

## Див. також

- [`InputLine` у довіднику бібліотеки](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [Діалоги та елементи керування](../09-dialogs-and-controls.md)
