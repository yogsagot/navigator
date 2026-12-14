<!-- source: ab11515117ab -->
# CheckBoxes

ایک دوسرے سے آزاد آن/آف خانوں کا ایک کالم: Turbo Vision کا `TCheckBoxes`۔ اس کی `value` ایک عدد ہے، ہر آئٹم کے لیے ایک بٹ، اس لیے تین خانوں میں سے پہلا اور آخری نشان زد ہوں تو یہ `0b101` پڑھی جاتی ہے۔ یہ ایک [Cluster](cluster.md) ہے، جیسے [RadioButtons](radio-buttons.md) ہیں۔

![ایک ڈائیلاگ باکس میں تین چیک باکس، پہلا اور آخری نشان زد، درمیانی ملا جلا](../../en/widgets/shots/check-boxes.svg)

## مارک اپ میں

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: How to copy.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Copy"

    CheckBoxes:
        id: options
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"]
        tooltips: ["Keep the files' modes and owners", "", "Read each file back after writing it"]
```

نشانات Python سے ایک عدد کے طور پر ابتدائی طور پر دیں: `dialog.options.value = 0b101`۔

## Python میں

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=40, modal_height=10)
    CheckBoxes(parent=dialog, x=2, y=2, width=36, height=3,
               items=["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"],
               value=0b101, mixed=0b010)
    return dialog
```

اسے بٹ کے حساب سے یا کیپشن کے حساب سے واپس پڑھیں:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` کسی خانے کو `[?]` دکھاتا ہے، نہ آن نہ آف: ایک ڈائیلاگ باکس جو کئی ایسی چیزوں پر ہو جو آپس میں متفق نہیں۔ ایسا بٹ `value` میں آف ہوتا ہے۔ ایک دبانا اسے آن کر دیتا ہے؛ `tristate` میں موجود بٹ دوبارہ `[?]` پر واپس آ سکتا ہے۔

## پراپرٹیز

| پراپرٹی | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `items` | `[]` | کیپشن، ہر ایک کے ساتھ اختیاری `~A~` حرف۔ |
| `value` | `0` | نشان زد خانے، آئٹم *i* کے لیے بٹ *i*۔ |
| `mixed` | `0` | وہ خانے جو `[?]` دکھائے جاتے ہیں۔ |
| `tristate` | `0` | وہ خانے جنہیں دبانا واپس `[?]` پر لا سکتا ہے۔ |
| `sel` | `0` | وہ آئٹم جس پر کی بورڈ ہے؛ اسے ہلانے سے کچھ نشان زد نہیں ہوتا۔ |
| `enable_mask` | `-1` | وہ آئٹم جو بدلے جا سکتے ہیں، ہر ایک کا ایک بٹ؛ صاف بٹ آئٹم کو مدھم (غیر فعال) کر دیتا ہے۔ |
| `tooltips` | `[]` | ہر آئٹم کا ٹول ٹپ، `items` کے ساتھ ترتیب میں۔ |
| `checked` | | نشان زد کیپشن، ان کے `~` نشانات کے بغیر (صرف پڑھنے کے لیے)۔ |

`height` میں جتنی قطاریں سما سکتی ہیں اس سے زیادہ قطاریں اگلے کالم میں چلی جاتی ہیں۔ نشانات ایپلیکیشن کے `--marks` (`[X]`، `[■]`...) کی پیروی کرتے ہیں، یا اسٹائل پراپرٹی `look` کی۔

## کلیدیں

| کلید | یہ کیا کرتی ہے |
|---|---|
| Up, Down, Home, End | آئٹمز کے درمیان حرکت |
| Left, Right | اگلا کالم، جب کئی ہوں |
| Space | آئٹم کو نشان زد کرنا یا نشان ہٹانا |
| Alt+حرف، حرف | اس آئٹم کو نشان زد کرنا یا نشان ہٹانا جس کا کیپشن اس حرف کو نمایاں کرتا ہے |

کلک پوائنٹر کے نیچے والے آئٹم کو نشان زد کرتا ہے۔

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `CheckBoxes`](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md)، [Cluster](cluster.md)، [GroupBox](group-box.md)
- [ڈائیلاگ باکس اور کنٹرول](../09-dialogs-and-controls.md)
