<!-- source: 9e5d10a7bc22 -->
# GroupBox

متعلقہ کنٹرولز کے گرد عنوان والا ایک اکہرا فریم، جیسے DOS Navigator کی *سسٹم معلومات* اپنے خانے بناتی تھی: Turbo Vision کا فریم والا ویو جس کی اوپری لائن پر ایک لیبل ہو۔ یہ کبھی کی بورڈ نہیں لیتا؛ اس کے اندر کے کنٹرول لیتے ہیں۔

![دو چیک باکسوں کے گرد Options عنوان والا گروپ باکس](../../en/widgets/shots/group-box.svg)

## مارک اپ میں

چائلڈز باکس کے اپنے کوآرڈینیٹس میں رکھے جاتے ہیں؛ فریم ہر طرف بیرونی قطار اور کالم لیتا ہے، اس لیے پہلا خالی سیل `x: 1`، `y: 1` ہے۔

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

## Python میں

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

## پراپرٹیز

| پراپرٹی | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `title` | `""` | اوپری کنارے پر کیپشن، دو سیل اندر، دونوں طرف ایک خالی جگہ کے ساتھ؛ `~A~` حصہ شارٹ کٹ کے رنگ میں ڈرا ہوتا ہے۔ خالی: کوئی کیپشن نہیں۔ |

| اسٹائل پراپرٹی | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `border` | `single` | فریم کے حروف: باکس کے حروف کے سیٹوں میں سے ایک (`single`، `double`...)۔ |

اس کے حصے `title` اور `shortcut` ہیں، تاکہ اسٹائل شیٹ کیپشن اور اس کے نمایاں حرف کو رنگ دے سکے۔

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `GroupBox`](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md)، [CheckBoxes](check-boxes.md)، [RadioButtons](radio-buttons.md)
- [اسٹائل شیٹس](../06-stylesheets.md)
