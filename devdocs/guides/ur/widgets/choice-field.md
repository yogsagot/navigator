<!-- source: 5cc31465d886 -->
# ChoiceField

ایک ہی قطار میں ایک کیپشن، ایک [ChoiceLine](choice-line.md) اور `▐↓▌` بٹن جو اس کے انتخاب کی فہرست کھولتا ہے: ایک [Field](field.md) جس کی ویلیو ایک مقررہ فہرست میں سے صرف ایک ہو سکتی ہے۔ یہ صرف مارک اپ ہے، تین ویجٹس کا ایک `HorizontalLayout`۔

![ایک ڈائیلاگ باکس میں دو choice fields، مالک "root" اور گروپ "staff"](../../en/widgets/shots/choice-field.svg)

## مارک اپ میں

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

## Python میں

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

`value` اور `choices` لائن اور بٹن کی پراپرٹیز کے عرف (alias) ہیں، اس لیے بلانے والا کبھی اندر نہیں جاتا: `dialog.owner.value`۔ عرف اپنے ہدف تک تب ہی پہنچتا ہے جب فیلڈ اپنے چائلڈز بنا چکی ہو، اس لیے انہیں کنسٹرکٹر کی ورڈز کے طور پر نہیں بلکہ اسے بنانے کے بعد سیٹ کریں۔

## پراپرٹیز

| پراپرٹی | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `label_text` | `""` | کیپشن، جس میں ایک `~A~` حرف لائن پر فوکس لاتا ہے۔ |
| `label_width` | `12` | لائن سے پہلے کیپشن جتنے کالم لیتا ہے۔ |
| `value` | `""` | لائن میں موجود متن: `choices` میں سے ایک، یا وہ جس سے اسے ابتدائی ویلیو دی گئی۔ |
| `choices` | `[]` | وہ جو بٹن کھولی گئی فہرست میں دکھاتا ہے۔ |
| `key` | `""` | یہ نام کے ذریعے کیا ترمیم کرتا ہے، اس صفحے کے لیے جو اپنی فیلڈز کو ابتدائی ویلیو دیتا اور جمع کرتا ہے۔ |

یہ ایک قطار اونچا ہوتا ہے؛ اس کے نیچے `height: 1` نہ لکھیں۔ چائلڈز `caption`، `entry` اور `history` ہیں۔

## کلیدیں

[ChoiceLine](choice-line.md) کی طرح: Tab، Shift+Tab، Esc، Up، Down اور Alt+حرف کے سوا ہر کلید فہرست کھولتی ہے، اور پرنٹ ہونے والی کلید اس میں تلاش کرتی ہے۔ Alt اور کیپشن کا حرف کی بورڈ کو لائن میں لاتے ہیں۔

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `ChoiceField`](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md)، [Field](field.md)، [DropDown](drop-down.md)
- [ڈائیلاگ باکس اور کنٹرول](../09-dialogs-and-controls.md)
