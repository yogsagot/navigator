<!-- source: c5da391243bf -->
# InputLine

یک خط متن ویرایش‌پذیر با مکان‌نمای متن (caret): `TInputLine` در Turbo Vision. معمولاً در یک کادر گفتگو قرار دارد،
اغلب درون یک [Field](field.md) که یک عنوان و یک دکمهٔ تاریخچه به آن می‌افزاید.

![یک خط ورودی در یک کادر گفتگو، با متن «readme.txt»](../../en/widgets/shots/input-line.svg)

## در نشانه‌گذاری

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

`value` مقداردهی می‌شود، هرگز پیوند داده نمی‌شود: ویجت با هر فشردن کلید آن را مقدار می‌دهد. متن آغازین را از
Python بدهید (`dialog.new_name.value = "readme.txt"`) یا به صورت آرگومان کلیدواژه‌ای سازنده.

## در Python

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

متن را از `accept()` یا پس از پاسخ دادن کادر گفتگو بازخوانی کنید: `name.value`.

## ویژگی‌ها

| ویژگی | پیش‌فرض | چیست |
|---|---|---|
| `value` | `""` | متن. مقداردهی می‌شود، هرگز پیوند داده نمی‌شود. |
| `max_length` | `0` | بلندترین متنی که می‌پذیرد؛ `0` یعنی بدون محدودیت. |
| `password` | `False` | هر نویسه را به صورت `*` نمایش می‌دهد و چیزی از آن را کپی نمی‌کند. |

## کلیدها

| کلید | کار آن |
|---|---|
| Left، Right، Home، End | جابه‌جا کردن مکان‌نمای متن؛ Ctrl+Left/Right واژه به واژه؛ با Shift، انتخاب |
| Backspace، Delete | پاک کردن یک نویسه، یا انتخاب |
| Ctrl+Insert، Ctrl+C | کپی کردن انتخاب |
| Shift+Insert، Ctrl+V | چسباندن |
| Down | باز کردن تاریخچه، وقتی خط تاریخچه دارد |

فشردن دکمهٔ ماوس مکان‌نمای متن را زیر اشاره‌گر می‌گذارد، کشیدن انتخاب می‌کند و دوبار کلیک یک واژه را انتخاب می‌کند.

## همچنین ببینید

- [`InputLine` در مرجع کتابخانه](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md)، [MaskedLine](masked-line.md)، [HexLine](hex-line.md)
- [کادرهای گفتگو و کنترل‌ها](../09-dialogs-and-controls.md)
