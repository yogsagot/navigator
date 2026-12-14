<!-- source: 2238d4e7a151 -->
# TimeField

ایک کیپشن، وقت رکھنے والی ایک لائن اور `▐↓▌` بٹن جو وقت چننے کے لیے گھڑی کا ڈائل کھولتا ہے: ایک [Field](field.md) جس کا تاریخچے والا بٹن ایک [TimeButton](time-button.md) ہے۔ لائن ایک [MaskedLine](masked-line.md) ہے جس میں ہندسے ان جگہوں پر ہیں جو `time_format` انہیں دیتا ہے۔

![ایک ڈائیلاگ باکس میں 09:30:00 رکھنے والی وقت کی فیلڈ](../../en/widgets/shots/time-field.svg)

## مارک اپ میں

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.time_field import TimeField

#: Ask when the alarm rings.
AlarmDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Alarm"

    TimeField:
        id: rings
        x: 2
        y: 2
        width: 24
        height: 1
        label_text: "~R~ings at"
        label_width: 10
        time_format: "%H:%M:%S"
```

[DateField](date-field.md) کی طرح، `TimeField` کی اپنی کوئی اونچائی نہیں: `height: 1` لکھیں۔ `value` لائن کا متن ہے، `time_format` کے لکھنے کے طریقے میں؛ فیلڈ بن جانے کے بعد اسے سیٹ کریں۔

12 گھنٹے والا فارمیٹ (`%I:%M %p`) `am`/`pm` کے ساتھ پڑھا اور لکھا جاتا ہے؛ `%S` کے بغیر فارمیٹ گھڑی کے ڈائل سے بھی سیکنڈ نکال دیتا ہے۔

## Python میں

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.time_field import TimeField


def example() -> Dialog:
    dialog = Dialog(title="Alarm", modal_width=40, modal_height=8)
    rings = TimeField(parent=dialog, x=2, y=2, width=24, height=1, label_text="~R~ings at", label_width=10,
                      time_format="%H:%M:%S")
    rings.value = "09:30:00"    # an alias of the line's value: set once the field is built
    return dialog
```

## پراپرٹیز

| پراپرٹی | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `label_text` | `""` | کیپشن، ایک `~A~` حصے کے ساتھ۔ |
| `label_width` | `12` | لائن شروع ہونے سے پہلے کیپشن کتنے کالم لیتا ہے۔ |
| `time_format` | `"%H:%M:%S"` | لائن وقت کیسے لکھتی ہے، `strftime` کی ہدایات میں۔ |
| `value` | `""` | لائن کا متن (اس کی `MaskedLine` کی `value` کا عرف)۔ |

اس کے چائلڈز کی ids ہیں: `caption` ([Label](label.md))، `entry` ([MaskedLine](masked-line.md)) اور `picker` ([TimeButton](time-button.md))۔

## کلیدیں

| کلید | یہ کیا کرتی ہے |
|---|---|
| ہندسے | فارمیٹ کی دی ہوئی جگہوں پر ٹائپ ہوتے ہیں |
| Up، Down | کیریٹ (caret) کے نیچے والی جگہ کے حساب سے وقت کو ایک قدم بدلنا، دن کے گرد گھومتے ہوئے |
| Alt+Down | گھڑی کا ڈائل کھولنا |
| Alt+حرف | کیپشن کا نشان زد حرف لائن کو فوکس دیتا ہے |

قدم گھڑی کی طرح آگے منتقل ہوتا ہے: `23:59:30` جمع ایک منٹ `00:00:30` ہے۔

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `TimeField`](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md)، [DateField](date-field.md)، [MaskedField](masked-field.md)، [Field](field.md)
- [ڈائیلاگ باکس اور کنٹرول](../09-dialogs-and-controls.md)
