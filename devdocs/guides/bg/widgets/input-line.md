<!-- source: c5da391243bf -->
# InputLine

Един ред текст за редактиране с текстов курсор: `TInputLine` на Turbo Vision. Обикновено стои в диалогов прозорец,
често в [Field](field.md), който добавя надпис и бутон за история.

![Поле за въвеждане в диалогов прозорец, съдържащо „readme.txt“](../../en/widgets/shots/input-line.svg)

## В маркирането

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

`value` получава начална стойност, но никога не се обвързва: уиджетът го присвоява при всяко натискане на клавиш.
Задайте начален текст от Python (`dialog.new_name.value = "readme.txt"`) или като ключов аргумент на конструктора.

## В Python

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

Прочетете текста от `accept()` или след като диалоговият прозорец отговори: `name.value`.

## Свойства

| Свойство | По подразбиране | Какво е |
|---|---|---|
| `value` | `""` | Текстът. Получава начална стойност, никога не се обвързва. |
| `max_length` | `0` | Най-дългият текст, който приема; `0` за без ограничение. |
| `password` | `False` | Показва всеки знак като `*` и не копира нищо от него. |

## Клавиши

| Клавиш | Какво прави |
|---|---|
| Left, Right, Home, End | Местят текстовия курсор; Ctrl+Left/Right по думи; с Shift маркират |
| Backspace, Delete | Изтриват знак или маркираното |
| Ctrl+Insert, Ctrl+C | Копират маркираното |
| Shift+Insert, Ctrl+V | Поставят |
| Down | Разгъва историята, когато редът има такава |

Натискане слага текстовия курсор под показалеца на мишката, влачене маркира, а двойно щракване маркира дума.

## Вижте също

- [`InputLine` в справочника на библиотеката](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [Диалогови прозорци и контроли](../09-dialogs-and-controls.md)
