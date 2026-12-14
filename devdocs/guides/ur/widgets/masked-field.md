<!-- source: 36b89890519f -->
# MaskedField

ایک کیپشن اور ایک [MaskedLine](masked-line.md) ساتھ ساتھ: مقررہ جگہوں پر ہندسے، اور کچھ نہیں۔ [Field](field.md) کی شکل، ہسٹری بٹن کے بغیر۔

![ایک ڈائیلاگ باکس میں وقت رکھنے والا ماسک فیلڈ](../../en/widgets/shots/masked-field.svg)

## مارک اپ میں

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.masked_field import MaskedField

#: When to start.
StartDialog(Dialog):
    modal_width: 36
    modal_height: 9
    title: "Start"

    MaskedField:
        id: when
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~A~t"
        label_width: 6
        mask: "99:99"
```

## Python میں

<!-- shot: 42x11 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.masked_field import MaskedField


def example() -> Dialog:
    dialog = Dialog(title="Start", modal_width=36, modal_height=9)
    when = MaskedField(parent=dialog, x=2, y=2, width=13, label_text="~A~t", label_width=6, mask="99:99")
    when.value = "23:59"
    return dialog
```

`value` دونوں طرف اندر کی لائن (`field.entry.value`) تک پہنچتی ہے۔

## پراپرٹیز

| پراپرٹی | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `value` | `""` | لائن میں موجود متن (`entry.value` کا عرف)۔ |
| `label_text` | `""` | کیپشن، ایک `~A~` حصے کے ساتھ۔ |
| `label_width` | `12` | لائن شروع ہونے سے پہلے کیپشن کے کالم۔ |
| `mask` | `""` | شکل: `9` ہندسے کی جگہ، باقی سب جوں کا توں۔ |
| `base` | `10` | کوئی جگہ کون سے ہندسے لیتی ہے، `0` سے `base - 1` تک۔ |
| `page_keys` | `True` | آیا PgUp اور PgDn لائن کو دس دس قدم بدلتی ہیں، یا باہر کی طرف آگے بھیج دیتی ہیں۔ |
| `key` | `""` | فیلڈ نام کے لحاظ سے کیا ترمیم کرتا ہے، اس صفحے کے لیے جو اپنے فیلڈز کو ابتدائی ویلیوز دیتا اور جمع کرتا ہے۔ |

اس کے حصوں کی ids ہیں: `caption` (یعنی `Label`) اور `entry` (یعنی `MaskedLine`)۔

## کلیدیں

Alt+حرف کی بورڈ کو لائن میں لے جاتی ہے؛ باقی ہر کلید [MaskedLine](masked-line.md) کی ہے۔

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `MaskedField`](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md)، [Field](field.md)، [DateField](date-field.md)، [TimeField](time-field.md)
- [ڈائیلاگ باکس اور کنٹرول](../09-dialogs-and-controls.md)
