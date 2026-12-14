<!-- source: ff1567019586 -->
# ChoiceLine

ایک لائن جس میں انتخاب کیا جاتا ہے، کبھی ٹائپ نہیں کیا جاتا: اس کا متن صرف ایک مقررہ فہرست سے آ سکتا ہے، جسے اس کے ساتھ والا `▐↓▌` بٹن کھولتا ہے۔ یہ [InputLine](input-line.md) جیسی دکھتی ہے اور اسی طرح فوکس لیتی ہے، اس لیے ٹائپنگ کی غلطی ہو ہی نہیں سکتی۔ زیادہ تر ڈائیلاگ باکس اسے [ChoiceField](choice-field.md) کے ذریعے استعمال کرتے ہیں، جو کیپشن اور بٹن شامل کرتا ہے۔

!["root" لیے ہوئے ایک انتخابی لائن، اپنے فہرست کھولنے والے بٹن کے ساتھ](../../en/widgets/shots/choice-line.svg)

## مارک اپ میں

فہرست بٹن کی ہوتی ہے، ایک `History` جسے `choices` دیے گئے ہوں اور جو لائن سے منسلک ہو:

```nml
from navml.widgets.dialog.choice_line import ChoiceLine
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.label import Label

#: Give a file to another user.
OwnerDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Owner"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~O~wner"
        link: owner

    ChoiceLine:
        id: owner
        x: 11
        y: 2
        width: 24

    History:
        x: 35
        y: 2
        width: 3
        height: 1
        link: owner
        choices: ["root", "daemon", "www-data", "nobody"]
```

## Python میں

<!-- shot: 46x10 -->
```python
from navml.widgets.dialog.choice_line import ChoiceLine
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=40, modal_height=8)
    owner = ChoiceLine(parent=dialog, x=11, y=2, width=24, value="root")
    History(parent=dialog, x=35, y=2, width=3, height=1, link=owner,
            choices=["root", "daemon", "www-data", "nobody"])
    Label(parent=dialog, x=2, y=2, width=8, text="~O~wner", link=owner)
    return dialog
```

`owner.drop()` کوڈ سے فہرست کھولتا ہے؛ `owner.value` انتخاب ہے۔

## پراپرٹیز

`ChoiceLine` [InputLine](input-line.md) کی پراپرٹیز میں کوئی پراپرٹی شامل نہیں کرتی: `value` متن ہے، بٹن کے `choices` میں سے ایک یا وہ جو اسے ابتدائی طور پر دیا گیا تھا۔ فہرست منسلک `History` کے `choices` ہیں۔

## کلیدیں

| کلید | یہ کیا کرتی ہے |
|---|---|
| نیچے دی گئی کلیدوں کے سوا کوئی بھی کلید، Enter سمیت | فہرست کھولتی ہے؛ قابلِ طباعت کلید اس کی تلاش بھی شروع کرتی ہے، اس لیے `ro` لکھنے سے `root` پر پہنچتے ہیں |
| Tab, Shift+Tab, Esc, Alt+حرف | ڈائیلاگ باکس کے لیے چھوڑ دی جاتی ہیں |
| Up, Down | ڈائیلاگ باکس کے لیے چھوڑ دی جاتی ہیں |

کلک بھی فہرست کھولتا ہے؛ پیسٹ قبول نہیں کیا جاتا۔ کھلی ہوئی فہرست میں Enter یا ڈبل کلک آئٹم لے لیتا ہے اور Esc لائن کو جیسی تھی ویسی چھوڑ دیتا ہے۔

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `ChoiceLine`](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md)، [HistoryList](history-list.md)، [DropDown](drop-down.md)
- [ڈائیلاگ باکس اور کنٹرول](../09-dialogs-and-controls.md)
