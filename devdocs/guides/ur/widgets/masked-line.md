<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

ایک لائن جس کے ہندسوں کی جگہیں مقرر ہیں: تاریخ، وقت، فائل موڈ۔ الگ کرنے والے نشانات لائن کا حصہ ہیں اور ان پر ٹائپ نہیں کیا جا سکتا؛ صرف ہندسہ اندر جاتا ہے، ہندسے کی جگہ پر۔ نیچے ایک [InputLine](input-line.md) ہے، اس لیے یہ وہاں بیٹھتی ہے جہاں InputLine بیٹھتی۔

![ایک ڈائیلاگ باکس میں دو ماسک والی لائنیں: ایک تاریخ اور ایک آکٹل فائل موڈ](../../en/widgets/shots/masked-line.svg)

## مارک اپ میں

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine

#: Set a file's date and mode.
StampDialog(Dialog):
    modal_width: 36
    modal_height: 11
    title: "Stamp"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~D~ate"
        link: date

    MaskedLine:
        id: date
        x: 11
        y: 2
        width: 12
        mask: "99-99-9999"

    Label:
        x: 2
        y: 4
        width: 8
        text: "~M~ode"
        link: mode

    MaskedLine:
        id: mode
        x: 11
        y: 4
        width: 6
        mask: "9999"
        base: 8
```

`mask` شکل ہے: `9` ہندسے کی جگہ ہے، `A` بارہ گھنٹے والے وقت کے `am`/`pm` کے `a` یا `p` کی جگہ، اور باقی ہر چیز ویسی ہی ڈرا ہوتی ہے اور اس پر سے گزرا جاتا ہے۔ `mask_for("%d-%m-%Y")` (اسی ماڈیول میں) `strftime` فارمیٹ سے ایک ماسک بناتا ہے۔

## Python میں

<!-- shot: 42x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine


def example() -> Dialog:
    dialog = Dialog(title="Stamp", modal_width=36, modal_height=11)
    date = MaskedLine(parent=dialog, x=11, y=2, width=12, mask="99-99-9999", value="31-12-1999")
    mode = MaskedLine(parent=dialog, x=11, y=4, width=6, mask="9999", base=8, value="0644")
    Label(parent=dialog, x=2, y=2, width=8, text="~D~ate", link=date)
    Label(parent=dialog, x=2, y=4, width=8, text="~M~ode", link=mode)
    return dialog
```

`value` پورا متن ہے، الگ کرنے والے نشانات سمیت۔ خالی لائن تب تک خالی رہتی ہے جب تک کوئی ہندسہ نہ جائے؛ اس کے بعد خالی جگہ ایک اسپیس ہوتی ہے، اس لیے اسے تاریخ کے طور پر پڑھنے سے پہلے `value` جانچ لیں۔

## پراپرٹیز

| پراپرٹی | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `mask` | `""` | شکل: `9` ہندسے کی جگہ، `A` `am`/`pm` کی جگہ، باقی سب جوں کا توں۔ |
| `base` | `10` | کسی جگہ پر کون سے ہندسے آ سکتے ہیں، `0` سے `base - 1` تک؛ فائل موڈ کے لیے آٹھ۔ |
| `page_keys` | `True` | آیا PgUp اور PgDn جگہ کو دس دس بدلتی ہیں؛ بند ہو تو وہ باہر کی طرف آگے چلی جاتی ہیں۔ |
| `value` | `""` | متن، جیسے [InputLine](input-line.md) کا۔ |

## کلیدیں

| کلید | یہ کیا کرتی ہے |
|---|---|
| ایک ہندسہ | کیریٹ کے نیچے والی جگہ پر لکھتا ہے؛ کیریٹ اگلی جگہ پر چلا جاتا ہے |
| `a`, `p` | `am`/`pm` والی جگہ طے کرتی ہیں، کیریٹ جہاں بھی ہو |
| Left, Right, Home, End | جگہوں کے درمیان حرکت |
| Up, Down | کیریٹ کے نیچے والے عدد کو اس جگہ کی قدر جتنا بدلتی ہیں، حاصل آگے لے جاتے اور گھوم کر واپس آتے ہوئے |
| PgUp, PgDn | اس کے دس گنا بدلتی ہیں |
| Delete, Backspace | کیریٹ کے نیچے والی جگہ خالی کرتی ہیں؛ پھر Backspace پیچھے ہٹتی ہے |
| Alt+Down | [DateField](date-field.md) یا [TimeField](time-field.md) میں اپنے بٹن کا پکر کھولتی ہے |

باقی ہر کلید رد کی جاتی ہے، حروف اور پیسٹ سمیت، سوائے ڈائیلاگ باکس کی اپنی کلیدوں کے۔

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `MaskedLine`](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md)، [DateField](date-field.md)، [TimeField](time-field.md)، [InputLine](input-line.md)
- [ڈائیلاگ باکس اور کنٹرول](../09-dialogs-and-controls.md)
