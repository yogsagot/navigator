<!-- source: c5da391243bf -->
# InputLine

Кареткасы бар, түзөтүлүүчү тексттин бир сабы: Turbo Vision'дун `TInputLine` классы. Адатта ал диалогдо турат, көбүнчө аталыш жана тарых баскычын кошкон [Field](field.md) ичинде.

![Диалогдогу "readme.txt" кармаган киргизүү сабы](../../en/widgets/shots/input-line.svg)

## Белгилөөдө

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

`value` баштапкы маани менен толтурулат, эч качан байланыштырылбайт: виджет аны ар бир баскыч басылганда өзү ыйгарат. Баштапкы текстти Python'дон (`dialog.new_name.value = "readme.txt"`) же конструктордун ачкыч сөз аргументи катары бериңиз.

## Python'до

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

Текстти `accept()` ичинен же диалог жооп бергенден кийин кайра окуңуз: `name.value`.

## Касиеттер

| Касиет | Демейки | Эмне |
|---|---|---|
| `value` | `""` | Текст. Баштапкы маани менен толтурулат, эч качан байланыштырылбайт. |
| `max_length` | `0` | Ал кабыл алган эң узун текст; чек жок болсо `0`. |
| `password` | `False` | Ар бир белгини `*` катары көрсөтөт жана андан эч нерсе көчүрбөйт. |

## Баскычтар

| Баскыч | Эмне кылат |
|---|---|
| Left, Right, Home, End | Кареткани жылдырат; Ctrl+Left/Right сөз боюнча; Shift менен тандайт |
| Backspace, Delete | Бир белгини же тандалганды өчүрөт |
| Ctrl+Insert, Ctrl+C | Тандалганды көчүрөт |
| Shift+Insert, Ctrl+V | Коёт |
| Down | Сапта тарых болсо, аны ачат |

Басуу кареткани көрсөткүчтүн астына коёт, сүйрөө тандайт, ал эми кош чыкылдатуу сөздү тандайт.

## Ошондой эле караңыз

- [`InputLine` китепкананын маалымдамасында](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [Диалогдор жана башкаруу элементтери](../09-dialogs-and-controls.md)
