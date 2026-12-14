<!-- source: c5da391243bf -->
# InputLine

Један ред текста који се може уређивати, са текстуалним курсором: `TInputLine` из Turbo Vision-а. Обично стоји у
дијалогу, често унутар [Field](field.md), који додаје натпис и дугме историје.

![Ред за унос у дијалогу, са текстом „readme.txt“](../../en/widgets/shots/input-line.svg)

## У означавању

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

`value` се поставља, а никада не везује: виџет га додељује при сваком притиску тастера. Почетни текст дајте из
Python-а (`dialog.new_name.value = "readme.txt"`) или као именовани аргумент конструктора.

## У Python-у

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

Текст прочитајте из `accept()` или пошто дијалог одговори: `name.value`.

## Својства

| Својство | Подразумевано | Шта је |
|---|---|---|
| `value` | `""` | Текст. Поставља се, никада се не везује. |
| `max_length` | `0` | Најдужи текст који прихвата; `0` значи без ограничења. |
| `password` | `False` | Приказује сваки знак као `*` и ништа од њега не копира. |

## Тастери

| Тастер | Шта ради |
|---|---|
| Left, Right, Home, End | Померају текстуални курсор; Ctrl+Left/Right по речима; уз Shift, бирају |
| Backspace, Delete | Бришу знак или изабрани текст |
| Ctrl+Insert, Ctrl+C | Копирају изабрани текст |
| Shift+Insert, Ctrl+V | Убацују |
| Down | Отвара историју, када је ред има |

Притисак дугмета миша ставља текстуални курсор под показивач миша, превлачење бира текст, а двоклик бира реч.

## Видети такође

- [`InputLine` у референтном приручнику библиотеке](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [Дијалози и контроле](../09-dialogs-and-controls.md)
