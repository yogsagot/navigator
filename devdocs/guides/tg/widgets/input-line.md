<!-- source: c5da391243bf -->
# InputLine

Як сатри матни таҳриршаванда бо курсори матн (caret): `TInputLine`-и Turbo Vision. Одатан дар равзанаи гуфтугӯ ҷой
дорад, аксар вақт дар дохили [Field](field.md), ки навиштаҷот ва тугмаи таърих илова мекунад.

![Сатри ворид дар равзанаи гуфтугӯ бо матни «readme.txt»](../../en/widgets/shots/input-line.svg)

## Дар нишонагузорӣ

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

Ба `value` қимати аввала дода мешавад, ҳеҷ гоҳ пайваст намешавад: виҷет онро бо ҳар зарбаи тугма таъин мекунад.
Матни ибтидоиро аз Python (`dialog.new_name.value = "readme.txt"`) ё ҳамчун аргументи калидии конструктор диҳед.

## Дар Python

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

Матнро аз `accept()` ё пас аз ҷавоб додани равзанаи гуфтугӯ бозпас хонед: `name.value`.

## Хосиятҳо

| Хосият | Пешфарз | Чист |
|---|---|---|
| `value` | `""` | Матн. Қимати аввала дода мешавад, ҳеҷ гоҳ пайваст намешавад. |
| `max_length` | `0` | Дарозтарин матне, ки қабул мекунад; `0` бе маҳдудият. |
| `password` | `False` | Ҳар аломатро ҳамчун `*` нишон медиҳад ва ҳеҷ чизи онро нусха намебардорад. |

## Тугмаҳо

| Тугма | Чӣ мекунад |
|---|---|
| Left, Right, Home, End | Курсорро ҳаракат медиҳанд; Ctrl+Left/Right аз рӯи калимаҳо; бо Shift интихоб мекунанд |
| Backspace, Delete | Як аломат ё интихобро нест мекунанд |
| Ctrl+Insert, Ctrl+C | Интихобро нусха мебардоранд |
| Shift+Insert, Ctrl+V | Гузоштан (часпондан) |
| Down | Таърихро мекушояд, агар сатр таърих дошта бошад |

Пахш кардани тугмаи муш курсорро зери нишондиҳанда мегузорад, кашидан интихоб мекунад ва ду бор зер кардан калимаро
интихоб мекунад.

## Инчунин нигаред

- [`InputLine` дар маълумотномаи китобхона](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [Равзанаҳои гуфтугӯ ва унсурҳои идоракунӣ](../09-dialogs-and-controls.md)
