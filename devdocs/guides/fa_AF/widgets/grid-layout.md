<!-- source: 579f523063ca -->
# GridLayout

فرزندان در خانه‌های هم‌اندازه، با شمار ثابتی ستون، ردیف به ردیف پر می‌شوند. خودش چیزی رسم نمی‌کند: تنها فرزندانش را جای می‌دهد، از این رو این‌جا در حال نگه داشتن صفحه‌کلیدی از دکمه‌ها در یک کادر گفتگو نشان داده شده است.

![یک کادر گفتگو با نه دکمه در یک شبکهٔ سه در سه](../../en/widgets/shots/grid-layout.svg)

## در نشانه‌گذاری

فرزندان هیچ `x`، `y` یا اندازه‌ای نمی‌گیرند: چیدمان به هر کدام یک خانه می‌دهد. خود چیدمان مانند هر فرزند دیگر کادر گفتگو جای داده می‌شود.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout

#: A keypad.
KeypadDialog(Dialog):
    modal_width: 34
    modal_height: 14
    title: "Keypad"
    buttons: "ok"

    GridLayout:
        id: keys
        x: 2
        y: 2
        width: 30
        height: 8
        columns: 3
        spacing: 1

        Button:
            text: "~7~"
        Button:
            text: "~8~"
        Button:
            text: "~9~"
        Button:
            text: "~4~"
        Button:
            text: "~5~"
        Button:
            text: "~6~"
        Button:
            text: "~1~"
        Button:
            text: "~2~"
        Button:
            text: "~3~"
```

## در Python

<!-- shot: 40x16 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout


def example() -> Dialog:
    dialog = Dialog(title="Keypad", buttons="ok", modal_width=34, modal_height=14)
    keys = GridLayout(parent=dialog, x=2, y=2, width=30, height=8, columns=3, spacing=1)
    for digit in "789456123":
        Button(f"~{digit}~", parent=keys)
    return dialog
```

فرزندی که بعداً افزوده شود (`keys.add(...)`) یا پنهان شود (`button.visible = False`) بقیه را دوباره می‌چیند: فرزند پنهان خانه‌ای نمی‌گیرد.

## ویژگی‌ها

| ویژگی | پیش‌فرض | چیست |
|---|---|---|
| `columns` | `1` | چند خانه در یک ردیف. ردیف‌ها به شماری‌اند که فرزندان نمایان نیاز دارند. |
| `spacing` | `0` | خانه‌های خالی میان دو ستون و میان دو ردیف. |

همهٔ ستون‌ها هم‌پهنا و همهٔ ردیف‌ها هم‌بلندی‌اند؛ خانه‌هایی که از تقسیم باقی می‌مانند به ستون‌ها و ردیف‌های آخر می‌رسند. نه گسترش روی چند خانه هست و نه اندازهٔ جداگانه برای هر ستون، و راهنمایی‌های `basis` و `grow` فرزندان نادیده گرفته می‌شوند.

## همچنین ببینید

- [`GridLayout` در مرجع کتابخانه](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md)، [VerticalLayout](vertical-layout.md)، [DockLayout](dock-layout.md)، [StackLayout](stack-layout.md)
- [کادرهای گفتگو و کنترل‌ها](../09-dialogs-and-controls.md#چیدمانها)
