<!-- source: 9a294b3f4fbf -->
# DateField

ایک کیپشن، تاریخ رکھنے والی ایک لائن اور `▐↓▌` بٹن جو تاریخ چننے کے لیے کیلنڈر کھولتا ہے: ایک [Field](field.md) جس کا ہسٹری بٹن ایک [DateButton](date-button.md) ہے۔ لائن ایک [MaskedLine](masked-line.md) ہے جس میں ہندسے ان جگہوں پر ہوتے ہیں جو `date_format` انہیں دیتا ہے۔

![ایک ڈائیلاگ باکس میں 15-03-2026 رکھنے والا تاریخ کا فیلڈ](../../en/widgets/shots/date-field.svg)

## مارک اپ میں

```nml
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog

#: Ask when a task is due.
DueDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Due date"

    DateField:
        id: due
        x: 2
        y: 2
        width: 26
        height: 1
        label_text: "~D~ue on"
        label_width: 10
        date_format: "%d-%m-%Y"
```

[Field](field.md) کے برعکس، `DateField` کی اپنی کوئی اونچائی نہیں ہوتی: `height: 1` لکھیں۔ `value` لائن کا متن ہے، `date_format` کے لکھنے کے انداز میں۔ اسے Python سے ابتدائی ویلیو دیں (`dialog.due.value = "15-03-2026"`) اور اسی طرح واپس پڑھیں؛ `datetime.datetime.strptime(value, format)` اسے تاریخ میں بدل دیتا ہے۔

## Python میں

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Due date", modal_width=40, modal_height=8)
    due = DateField(parent=dialog, x=2, y=2, width=26, height=1, label_text="~D~ue on", label_width=10,
                    date_format="%d-%m-%Y")
    due.value = "15-03-2026"    # an alias of the line's value: set once the field is built
    return dialog
```

## پراپرٹیز

| پراپرٹی | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `label_text` | `""` | کیپشن، ایک `~A~` حصے کے ساتھ۔ |
| `label_width` | `12` | لائن شروع ہونے سے پہلے کیپشن کتنے کالم لیتا ہے۔ |
| `date_format` | `"%d-%m-%Y"` | لائن تاریخ کو کیسے لکھتی ہے، `strftime` کی ہدایات میں۔ |
| `value` | `""` | لائن میں موجود متن (اس کی `MaskedLine` کی `value` کا عرف)۔ |

اس کے چائلڈز کی ids ہیں: `caption` (یعنی [Label](label.md))، `entry` (یعنی [MaskedLine](masked-line.md)) اور `picker` (یعنی [DateButton](date-button.md))۔

## کلیدیں

| کلید | یہ کیا کرتی ہے |
|---|---|
| ہندسے | فارمیٹ کی دی ہوئی جگہوں پر ٹائپ ہوتے ہیں |
| Up، Down | کیریٹ کے نیچے والی جگہ کے حساب سے تاریخ بدلتی ہیں: ایک دن یا دس، ایک مہینہ یا دس، ایک سال سے ہزار تک |
| Alt+Down | کیلنڈر کھولتی ہے |
| Alt+حرف | کیپشن کا نشان زدہ حرف لائن کو فوکس دیتا ہے |

قدم بڑھانا کیلنڈر کی طرح آگے منتقل ہوتا ہے: `31-10-2026` اور ایک دن `01-11-2026` ہے۔

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `DateField`](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md)، [TimeField](time-field.md)، [MaskedField](masked-field.md)، [Field](field.md)
- [ڈائیلاگ باکس اور کنٹرول](../09-dialogs-and-controls.md)
