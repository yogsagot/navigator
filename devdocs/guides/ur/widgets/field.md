<!-- source: 42c4982f6bf9 -->
# Field

ایک کیپشن اور وہ لائن جس کا وہ نام ہے، ساتھ ساتھ، ایک اختیاری `▐↓▌` بٹن کے ساتھ جو پہلے ٹائپ کی گئی لائنیں کھولتا ہے: ایک قطار میں ایک [Label](label.md)، ایک [InputLine](input-line.md) اور ایک [History](history-list.md) بٹن۔ زیادہ تر ڈائیلاگ باکس متن کی ایک لائن اسی طرح مانگتے ہیں۔

![ایک ڈائیلاگ باکس میں دو فیلڈز، پہلا ہسٹری بٹن کے ساتھ](../../en/widgets/shots/field.svg)

## مارک اپ میں

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Connect to a server.
ConnectDialog(Dialog):
    modal_width: 50
    modal_height: 11
    title: "Connect"

    Field:
        id: host
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~H~ost"
        label_width: 8
        history_id: "connect_host"

    Field:
        id: user
        y: 4
        anchors:
            left: 2
            right: 2
        label_text: "~U~ser"
        label_width: 8
```

فیلڈ ایک سطر اونچا ہوتا ہے؛ `height: 1` نہ لکھیں۔ ایک ہی `history_id` والے فیلڈز میں ٹائپ کی گئی لائنیں ان سب میں پیش کی جاتی ہیں؛ OK لائن کو محفوظ کرتا ہے، Cancel نہیں کرتا۔

## Python میں

<!-- shot: 56x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Connect", modal_width=50, modal_height=11)
    host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8,
                 history_id="connect_host")
    host.value = "example.org"
    user = Field(parent=dialog, x=2, y=4, width=46, label_text="~U~ser", label_width=8)
    user.choices = ["root", "juris"]          # a fixed list instead of a history
    return dialog
```

`value` دونوں طرف اندر کی لائن (`field.entry.value`) تک پہنچتی ہے؛ اسے `accept()` سے پڑھیں۔

## پراپرٹیز

| پراپرٹی | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `value` | `""` | لائن میں موجود متن (`entry.value` کا عرف)۔ |
| `label_text` | `""` | کیپشن، ایک `~A~` حصے کے ساتھ۔ |
| `label_width` | `12` | لائن شروع ہونے سے پہلے کیپشن کے کالم۔ |
| `history_id` | `""` | وہ ہسٹری جس میں لائن یاد رکھی جاتی ہے؛ اس کا نام دینے سے `▐↓▌` بٹن دکھائی دیتا ہے، جو تین کالم لیتا ہے۔ |
| `choices` | `[]` | ایک مقررہ فہرست جو بٹن ہسٹری کے بجائے کھولتا ہے۔ |
| `key` | `""` | فیلڈ نام کے لحاظ سے کیا ترمیم کرتا ہے، اس صفحے کے لیے جو اپنے فیلڈز کو ابتدائی ویلیوز دیتا اور جمع کرتا ہے۔ |

اس کے حصوں کی ids ہیں: `caption` (یعنی `Label`)، `entry` (یعنی `InputLine`) اور `history` (بٹن)۔

## کلیدیں

| کلید | یہ کیا کرتی ہے |
|---|---|
| Alt+حرف | کی بورڈ کو لائن میں لے جاتی ہے، حرف وہ جسے کیپشن نشان زد کرتا ہے |
| Down | ہسٹری یا انتخاب کی فہرست کھولتی ہے |

باقی ہر کلید [InputLine](input-line.md) کی ہے۔

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `Field`](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md)، [Label](label.md)، [HistoryList](history-list.md)، [MaskedField](masked-field.md)
- [ڈائیلاگ باکس اور کنٹرول](../09-dialogs-and-controls.md)
