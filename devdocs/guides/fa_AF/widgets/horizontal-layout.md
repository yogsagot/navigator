<!-- source: c5561b764015 -->
# HorizontalLayout

فرزندان کنار هم، از چپ به راست، هر کدام به بلندی چیدمان. چیدمان پهنای هر فرزند را حساب می‌کند، پس فرزندانش `x`،
`width` یا `anchors` نمی‌گیرند: هر کدام با راهنمایی‌های سبک `basis` و `grow` جا می‌خواهد. چیدمان خودش چیزی رسم
نمی‌کند.

![یک ردیف جستجو: یک برچسب، یک خط ورودی که باقی جا را می‌گیرد، و یک دکمه](../../en/widgets/shots/horizontal-layout.svg)

## در نشانه‌گذاری

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout

#: A search row: the label and the button keep their size, the input line takes the rest.
SearchDialog(Dialog):
    modal_width: 50
    modal_height: 9
    title: "Search"
    buttons: "ok-cancel"

    HorizontalLayout:
        x: 2
        y: 2
        height: 1
        spacing: 1
        anchors:
            right: 2

        Label:
            text: "~F~ind"
            link: pattern
            style:
                basis: 5
                grow: 0

        InputLine:
            id: pattern

        Button:
            text: "~N~ext"
            flat: True
            style:
                basis: 10
                grow: 0
```

کادر گفتگو را بکشید تا بزرگ شود و تنها خط ورودی بزرگ می‌شود. فرزندی که چیزی نگوید `grow: 1` دارد و آنچه باقی
مانده را به‌طور برابر با هم‌نیاهایش تقسیم می‌کند. یک قاعدهٔ برگهٔ سبک این را یک‌جا برای یک کلاس کامل می‌گوید:
`Dialog Button { basis: 10; grow: 0 }`.

هر فرزند به بلندی چیدمان است. ردیف یک خانه بلندی دارد، پس دکمه `flat` است، چون سایهٔ دکمه به ردیف دوم نیاز دارد.

## در Python

<!-- shot: 56x11 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=50, modal_height=9)
    row = HorizontalLayout(parent=dialog, x=2, y=2, width=46, height=1, spacing=1)
    pattern = InputLine(value="*.py")
    Label(parent=row, text="~F~ind", link=pattern, inline_style={"basis": 5, "grow": 0})
    row.add(pattern)
    Button("~N~ext", parent=row, flat=True, inline_style={"basis": 10, "grow": 0})
    return dialog
```

روی ویجتی که از پیش ساخته شده، `merge_style({"basis": 10, "grow": 0})` راهنمایی‌ها را به آنچه دارد می‌افزاید.

## ویژگی‌ها

| ویژگی | پیش‌فرض | چیست |
|---|---|---|
| `spacing` | `0` | خانه‌های خالی میان دو فرزند نمایان. |
| `justify` | `"start"` | `start`، `center` یا `end`: جای فرزندان، وقتی هیچ‌کدام بزرگ نمی‌شوند و ردیف را پر نمی‌کنند. |

هر فرزند دو راهنمایی سبک دارد که چیدمان آن‌ها را می‌خواند:

| راهنمایی | پیش‌فرض | چیست |
|---|---|---|
| `basis` | `0` | خانه‌هایی که فرزند می‌خواهد و نخست، به ترتیب، به آن داده می‌شوند. |
| `grow` | `1` | وزن آن در آنچه پس از برآوردن همهٔ basisها باقی می‌ماند؛ `0` آن را در basis خودش نگه می‌دارد. |

فرزند پنهان نه جایی می‌گیرد و نه فاصله‌ای. تغییر سبک یا پنهان کردن یک فرزند بقیه را دوباره می‌چیند.

## همچنین ببینید

- [`HorizontalLayout` در مرجع کتابخانه](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md)، [GridLayout](grid-layout.md)، [DockLayout](dock-layout.md)، [Field](field.md)
- [کادرهای گفتگو و کنترل‌ها](../09-dialogs-and-controls.md#چیدمانها)
