<!-- source: 9e5d10a7bc22 -->
# GroupBox

یک قاب تکی عنوان‌دار گرداگرد کنترل‌های مرتبط، همان‌طور که *اطلاعات سیستم* در DOS Navigator جعبه‌هایش را رسم می‌کرد:
نمای قاب‌دار Turbo Vision با برچسبی روی خط بالایی‌اش. هرگز صفحه‌کلید را نمی‌گیرد؛ کنترل‌های درون آن می‌گیرند.

![یک جعبهٔ گروه با عنوان Options گرداگرد دو جعبهٔ انتخاب](../../en/widgets/shots/group-box.svg)

## در نشانه‌گذاری

فرزندان در مختصات خود جعبه جای می‌گیرند؛ قاب، ردیف و ستون بیرونی هر طرف را می‌گیرد، پس نخستین خانهٔ آزاد
`x: 1`، `y: 1` است.

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.group_box import GroupBox

#: Choose how to search.
SearchDialog(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Search"

    GroupBox:
        x: 2
        y: 2
        height: 4
        anchors:
            right: 2
        title: "~O~ptions"

        CheckBoxes:
            id: options
            x: 1
            y: 1
            height: 2
            anchors:
                right: 1
            items: ["~C~ase sensitive", "~W~hole words"]
```

## در Python

<!-- shot: 44x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.group_box import GroupBox


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=40, modal_height=10)
    box = GroupBox(parent=dialog, x=2, y=2, width=36, height=4, title="~O~ptions")
    CheckBoxes(parent=box, x=1, y=1, width=34, height=2, items=["~C~ase sensitive", "~W~hole words"])
    return dialog
```

## ویژگی‌ها

| ویژگی | پیش‌فرض | چیست |
|---|---|---|
| `title` | `""` | عنوان روی لبهٔ بالایی، دو خانه به درون، با یک فاصلهٔ خالی در هر طرف؛ بخش `~A~` به رنگ میانبر رسم می‌شود. خالی: بدون عنوان. |

| ویژگی سبک | پیش‌فرض | چیست |
|---|---|---|
| `border` | `single` | نویسه‌های قاب: یکی از مجموعه‌نویسه‌های جعبه (`single`، `double`...). |

بخش‌های آن `title` و `shortcut` هستند، تا برگهٔ سبک بتواند عنوان و حرف برجسته‌اش را رنگ کند.

## همچنین ببینید

- [`GroupBox` در مرجع کتابخانه](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md)، [CheckBoxes](check-boxes.md)، [RadioButtons](radio-buttons.md)
- [برگه‌های سبک](../06-stylesheets.md)
