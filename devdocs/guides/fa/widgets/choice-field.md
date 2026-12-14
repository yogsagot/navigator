<!-- source: 5cc31465d886 -->
# ChoiceField

یک عنوان، یک [ChoiceLine](choice-line.md) و دکمهٔ `▐↓▌` که گزینه‌هایش را باز می‌کند، در یک ردیف: یک
[Field](field.md) که مقدارش فقط می‌تواند یکی از یک فهرست ثابت باشد. تنها با نشانه‌گذاری ساخته شده، یک
`HorizontalLayout` از سه ویجت.

![دو فیلد انتخاب در یک کادر گفتگو، مالک «root» و گروه «staff»](../../en/widgets/shots/choice-field.svg)

## در نشانه‌گذاری

```nml
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog

#: Give a file to another user and group.
OwnerDialog(Dialog):
    modal_width: 44
    modal_height: 10
    title: "Owner"

    ChoiceField:
        id: owner
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~O~wner"
        label_width: 8
        choices: ["root", "daemon", "www-data", "nobody"]

    ChoiceField:
        id: group
        y: 4
        anchors:
            left: 2
            right: 2
        label_text: "~G~roup"
        label_width: 8
        choices: ["root", "staff", "users"]
```

## در Python

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=44, modal_height=10)
    owner = ChoiceField(parent=dialog, x=2, y=2, width=40, label_text="~O~wner", label_width=8)
    owner.choices = ["root", "daemon", "www-data", "nobody"]
    owner.value = "root"
    group = ChoiceField(parent=dialog, x=2, y=4, width=40, label_text="~G~roup", label_width=8)
    group.choices = ["root", "staff", "users"]
    group.value = "staff"
    return dialog
```

`value` و `choices` نام‌های مستعار ویژگی‌های خط و دکمه‌اند، پس فراخواننده هرگز به درون آن دست نمی‌برد:
`dialog.owner.value`. نام مستعار تنها وقتی به هدفش می‌رسد که فیلد فرزندانش را ساخته باشد، پس آن‌ها را پس از
ساختن فیلد تنظیم کنید، نه به‌صورت آرگومان کلیدواژه‌ای سازنده.

## ویژگی‌ها

| ویژگی | پیش‌فرض | چیست |
|---|---|---|
| `label_text` | `""` | عنوان، با یک حرف `~A~` که فوکوس را به خط می‌برد. |
| `label_width` | `12` | ستون‌هایی که عنوان پیش از خط می‌گیرد. |
| `value` | `""` | متن درون خط: یکی از `choices`، یا آنچه با آن مقداردهی اولیه شده است. |
| `choices` | `[]` | آنچه دکمه باز می‌کند. |
| `key` | `""` | آنچه ویرایش می‌کند، به نام، برای صفحه‌ای که فیلدهایش را مقداردهی و جمع‌آوری می‌کند. |

ارتفاعش یک ردیف است؛ زیر آن `height: 1` ننویسید. فرزندان آن `caption`، `entry` و `history` هستند.

## کلیدها

همان کلیدهای [ChoiceLine](choice-line.md): هر کلیدی جز Tab، Shift+Tab، Esc، Up، Down و Alt+حرف فهرست را باز
می‌کند، و کلید چاپ‌پذیر در آن جستجو می‌کند. Alt و حرف عنوان صفحه‌کلید را در خط می‌گذارد.

## همچنین ببینید

- [`ChoiceField` در مرجع کتابخانه](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md)، [Field](field.md)، [DropDown](drop-down.md)
- [کادرهای گفتگو و کنترل‌ها](../09-dialogs-and-controls.md)
