<!-- source: 61af99a2ba22 -->
# VerticalLayout

فرزندان یکی زیر دیگری، از بالا به پایین، هر کدام به پهنای چیدمان. چیدمان بلندی هر فرزند را حساب می‌کند، پس
فرزندانش `y`، `height` یا `anchors` نمی‌گیرند: هر کدام با راهنمایی‌های سبک `basis` و `grow` جا می‌خواهد. چیدمان
خودش چیزی رسم نمی‌کند.

![ستونی از خط‌های ورودی برچسب‌دار با ردیفی از دکمه‌ها در پایینش](../../en/widgets/shots/vertical-layout.svg)

## در نشانه‌گذاری

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.layout.vertical_layout import VerticalLayout

#: A column of captions and lines, then a row of buttons kept at the foot.
ConnectDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Connect"
    buttons: "none"

    VerticalLayout:
        x: 2
        y: 1
        anchors:
            right: 2
            bottom: 1

        Label:
            text: "~H~ost"
            link: host
            style:
                basis: 1
                grow: 0

        InputLine:
            id: host
            style:
                basis: 1
                grow: 0

        Label:
            text: "~U~ser"
            link: user
            style:
                basis: 1
                grow: 0

        InputLine:
            id: user
            style:
                basis: 1
                grow: 0

        #: Nothing in it: it takes the rows left over.
        Label:

        HorizontalLayout:
            spacing: 2
            justify: "center"
            style:
                basis: 2
                grow: 0

            Button:
                text: "~C~onnect"
                default: True
                style:
                    basis: 12
                    grow: 0

            Button:
                text: "Cancel"
                style:
                    basis: 10
                    grow: 0
```

هر فرزند یک basis ثابت و `grow: 0` دارد جز برچسب خالی، که آنچه باقی مانده را می‌گیرد: کادر گفتگو را بلندتر کنید و
دکمه‌ها در پایین می‌مانند. چیدمانی درون چیدمانی دیگر راه ساختن یک کادر از ردیف‌ها و ستون‌هاست.

## در Python

<!-- shot: 46x14 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.layout.vertical_layout import VerticalLayout

FIXED = {"basis": 1, "grow": 0}


def example() -> Dialog:
    dialog = Dialog(title="Connect", modal_width=40, modal_height=12, buttons="none")
    column = VerticalLayout(parent=dialog, x=2, y=1, width=36, height=9)
    for caption, value in (("~H~ost", "example.org"), ("~U~ser", "guest")):
        line = InputLine(value=value, inline_style=FIXED)
        Label(parent=column, text=caption, link=line, inline_style=FIXED)
        column.add(line)
    Label(parent=column)                                      # grows: the rest
    buttons = HorizontalLayout(parent=column, spacing=2, justify="center",
                               inline_style={"basis": 2, "grow": 0})
    Button("~C~onnect", parent=buttons, default=True, inline_style={"basis": 12, "grow": 0})
    Button("Cancel", parent=buttons, inline_style={"basis": 10, "grow": 0})
    return dialog
```

## ویژگی‌ها

| ویژگی | پیش‌فرض | چیست |
|---|---|---|
| `spacing` | `0` | ردیف‌های خالی میان دو فرزند نمایان. |
| `justify` | `"start"` | `start`، `center` یا `end`: جای فرزندان، وقتی هیچ‌کدام بزرگ نمی‌شوند و ستون را پر نمی‌کنند. |

هر فرزند دو راهنمایی سبک دارد که چیدمان آن‌ها را می‌خواند:

| راهنمایی | پیش‌فرض | چیست |
|---|---|---|
| `basis` | `0` | ردیف‌هایی که فرزند می‌خواهد و نخست، به ترتیب، به آن داده می‌شوند. |
| `grow` | `1` | وزن آن در آنچه پس از برآوردن همهٔ basisها باقی می‌ماند؛ `0` آن را در basis خودش نگه می‌دارد. |

فرزند پنهان نه جایی می‌گیرد و نه فاصله‌ای، پس پنهان کردن یکی شکاف را می‌بندد. فرزندی که ردیفی برایش نمانده به صفر
ردیف محدود می‌شود، به جای آنکه فرزندان پیش از خودش را بفشارد.

## همچنین ببینید

- [`VerticalLayout` در مرجع کتابخانه](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md)، [GridLayout](grid-layout.md)، [DockLayout](dock-layout.md)، [StackLayout](stack-layout.md)
- [کادرهای گفتگو و کنترل‌ها](../09-dialogs-and-controls.md#چیدمانها)
