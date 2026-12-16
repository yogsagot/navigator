<!-- source: 150e2eb92d86 -->
# Spacer

فضای خالی: ویجتی که ناحیه‌اش را با پس‌زمینه‌اش پر می‌کند و هیچ چیز دیگر. در یک چیدمان فضایی را که باقی مانده می‌گیرد و همسایه‌هایش را از هم دور می‌کند. این‌جا *Help* را در سمت چپ یک ردیف دکمه و *OK* و *Cancel* را در سمت راست نگه می‌دارد.

![کادر گفتگویی که دکمه‌هایش از هم جدا ایستاده‌اند: Help در چپ، OK و Cancel در راست](../../en/widgets/shots/spacer.svg)

## در نشانه‌گذاری

دکمه‌ها پهنای خود (`basis`) را می‌خواهند و هیچ سهمی از باقی را نمی‌خواهند (`grow: 0`)؛ فاصله‌گذار چیزی نمی‌گوید، پس بزرگ می‌شود.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.spacer import Spacer

#: Buttons of its own, apart.
SaveDialog(Dialog):
    modal_width: 50
    modal_height: 8
    title: "Save"
    buttons: "none"

    StaticText:
        x: 2
        y: 2
        width: 46
        text: "Save the changes to readme.txt?"

    HorizontalLayout:
        x: 2
        y: 4
        width: 46
        height: 2
        spacing: 1

        Button:
            text: "~H~elp"
            style:
                basis: 10
                grow: 0
        Spacer:
        Button:
            text: "~O~K"
            default: True
            style:
                basis: 10
                grow: 0
        Button:
            text: "~C~ancel"
            style:
                basis: 10
                grow: 0
```

## در Python

<!-- shot: 56x10 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.spacer import Spacer


def example() -> Dialog:
    dialog = Dialog(title="Save", buttons="none", modal_width=50, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=46, text="Save the changes to readme.txt?")
    row = HorizontalLayout(parent=dialog, x=2, y=4, width=46, height=2, spacing=1)
    for caption in ("~H~elp", None, "~O~K", "~C~ancel"):
        if caption is None:
            Spacer(parent=row)                       # grows: the room between
        else:
            button = Button(caption, parent=row, default=caption == "~O~K")
            button.merge_style({"basis": 10, "grow": 0})
    return dialog
```

## ویژگی‌ها

هیچ ویژگی‌ای از خودش ندارد. با پس‌زمینهٔ سبک حل‌شده‌اش رسم می‌شود، پس یک قاعدهٔ برگهٔ سبک یا یک `inline_style` می‌تواند آن را رنگ کند؛ در یک چیدمان راهنمایی‌های `basis` و `grow` را می‌گیرد که هر فرزندی می‌گیرد (`grow` برابر 1 است مگر این‌که چیز دیگری بگوید).

`Spacer` تنها با Python نوشته شده است: یک زیرکلاس معمولی `Widget` با یک `render`، بدون نیمهٔ نشانه‌گذاری. این کوچک‌ترین نمونهٔ مؤلفه‌ای است که تنها Python است.

## همچنین ببینید

- [`Spacer` در مرجع کتابخانه](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md)، [VerticalLayout](vertical-layout.md)، [ButtonRow](button-row.md)
- [مؤلفه‌ها](../08-components.md)
