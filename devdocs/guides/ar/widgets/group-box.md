<!-- source: 9e5d10a7bc22 -->
# GroupBox

إطار مفرد ذو عنوان حول عناصر تحكم مترابطة، كما رسم DOS Navigator مربعاته في معلومات النظام: عرض مؤطَّر من Turbo Vision بتسمية على سطره العلوي. لا يأخذ لوحة المفاتيح أبدا؛ بل تأخذها عناصر التحكم التي بداخله.

![مربع مجموعة بعنوان Options حول مربعي اختيار](../../en/widgets/shots/group-box.svg)

## في الترميز

يوضع الأبناء بإحداثيات المربع نفسه؛ ويأخذ الإطار الصف والعمود الخارجيين في كل جانب، فأول خلية حرة هي `x: 1`، `y: 1`.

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

## في Python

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

## الخصائص

| الخاصية | القيمة الافتراضية | ما هي |
|---|---|---|
| `title` | `""` | العنوان على الحافة العليا، على بعد خليتين من الطرف، وبفراغ على كل جانب منه؛ ويُرسم المقطع `~A~` بلون الاختصار. فارغ: بلا عنوان. |

| خاصية النمط | القيمة الافتراضية | ما هي |
|---|---|---|
| `border` | `single` | محارف الإطار: إحدى مجموعات محارف الإطارات (`single`، `double`...). |

أجزاؤه هي `title` و`shortcut`، لتلوّن ورقة الأنماط العنوان والحرف المعلَّم فيه.

## انظر أيضا

- [`GroupBox` في مرجع المكتبة](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md)، [CheckBoxes](check-boxes.md)، [RadioButtons](radio-buttons.md)
- [أوراق الأنماط](../06-stylesheets.md)
