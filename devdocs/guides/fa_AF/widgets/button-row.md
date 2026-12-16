<!-- source: ae6b7e0dd26f -->
# ButtonRow

ردیف دکمه‌های خود یک کادر گفتگو: همهٔ دکمه‌ها با یک پهنا، به فاصلهٔ دو خانه از هم، در میانه. یک [HorizontalLayout](horizontal-layout.md) که دکمه‌هایی را می‌چیند که در غیر این صورت کادر گفتگو باید با دست بچیند.

![کادر گفتگویی با ردیف سه‌دکمه‌ای خودش: Replace، Skip و Cancel](../../en/widgets/shots/button-row.svg)

## در نشانه‌گذاری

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

`buttons: "none"` دکمه‌های OK و Cancel خود کادر گفتگو را کنار می‌گذارد؛ `buttons_row` به جای آن‌ها این دکمه‌ها را فهرست می‌کند، تا مانند دکمه‌های خود کادر گفتگو در آخر ترتیب Tab بیایند.

## در Python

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

## ویژگی‌ها

| ویژگی | پیش‌فرض | چیست |
|---|---|---|
| `button_width` | `11` | خانه‌هایی که هر دکمه می‌گیرد (نه خانه برای رو و نشانه‌ها، یکی برای سایه، یکی برای فاصله)؛ `0` اندازهٔ هر دکمه را از عنوانش می‌گیرد. |
| `spacing` | `2` | خانه‌های میان دو دکمه. |
| `justify` | `"center"` | جایی که ردیف می‌ایستد؛ چیزی بزرگ نمی‌شود، پس دکمه‌ها در میانه می‌مانند. |

ردیف دو ردیف بلندی دارد مگر این‌که چیز دیگری بگوید. `basis` (و `grow`) خود یک فرزند در `style:` آن بر `button_width` برتری دارد، و دکمهٔ پنهان جای خود را وامی‌گذارد تا بقیه در میانه بمانند.

## همچنین ببینید

- [`ButtonRow` در مرجع کتابخانه](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md)، [Dialog](dialog.md)، [HorizontalLayout](horizontal-layout.md)
- [کادرهای گفتگو و کنترل‌ها](../09-dialogs-and-controls.md)
