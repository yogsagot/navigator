<!-- source: 3ba862d1356b -->
# HexLine

کسی دوسری لائن کے متن کے بائٹس hex جوڑوں کی صورت میں، جن میں hex کے طور پر ترمیم ہوتی ہے: DOS Navigator کا `THexLine`، جسے ویوور کا *تلاش* باکس *تلاش کریں* کے نیچے رکھتا ہے۔ یہ اس [InputLine](input-line.md) کا متن دکھاتا اور اس میں ترمیم کرتا ہے جس کا نام اس کا `link` دیتا ہے؛ دونوں میں سے کسی میں بھی لکھنے سے دونوں بدل جاتے ہیں۔

![ایک ڈائیلاگ باکس جس میں ایک متن کی لائن ہے اور اس کے نیچے وہی متن hex بائٹس کی صورت میں](../../en/widgets/shots/hex-line.svg)

## مارک اپ میں

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.hex_line import HexLine
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Search for text or bytes.
SearchDialog(Dialog):
    modal_width: 48
    modal_height: 11
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 6
        text: "~T~ext"
        link: text

    InputLine:
        id: text
        x: 9
        y: 2
        anchors:
            right: 2

    Label:
        x: 2
        y: 4
        width: 6
        text: "~H~ex"
        link: bytes

    HexLine:
        id: bytes
        x: 9
        y: 4
        height: 1
        anchors:
            right: 2
        link: text
```

## Python میں

<!-- shot: 54x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.hex_line import HexLine
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Find", modal_width=48, modal_height=11)
    text = InputLine(parent=dialog, x=9, y=2, width=37, value="Navigator")
    hexes = HexLine(parent=dialog, x=9, y=4, width=37, height=1, link=text)
    Label(parent=dialog, x=2, y=2, width=6, text="~T~ext", link=text)
    Label(parent=dialog, x=2, y=4, width=6, text="~H~ex", link=hexes)
    return dialog
```

`data` بائٹس رکھتا ہے۔ یہ `encoding` میں متن ہوتے ہیں، لیکن hex ترمیم ایسے بائٹس بنا سکتی ہے جو اس میں متن نہیں ہوتے (UTF-8 میں `FF`): `data` انہیں رکھتا ہے، اور متن کی لائن جو ڈی کوڈ نہ ہو اس کے لیے `U+FFFD` دکھاتی ہے۔ جب آپ کو بائٹس چاہییں تو متن نہیں، `data` پڑھیں۔

## پراپرٹیز

| پراپرٹی | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `link` | `None` | وہ `InputLine` جس کا متن یہ دکھاتا ہے؛ مارک اپ میں، اسی دستاویز کا ایک `id`۔ |
| `encoding` | `"utf-8"` | متن بائٹس میں کس انکوڈنگ میں ہے۔ |
| `data` | `b""` | بائٹس، جو ہر ترمیم پر پورے کے پورے بدل دیے جاتے ہیں۔ |
| `cursor` | `0` | وہ بائٹ جس پر کرسر ہے۔ |
| `low` | `False` | آیا کرسر بائٹ کے نچلے نِبل (nibble) پر ہے۔ |

## کلیدیں

| کلید | یہ کیا کرتی ہے |
|---|---|
| `0`-`9`, `A`-`F` | پہلے اونچا نِبل، پھر نچلا سیٹ کرتی ہیں، پھر آگے بڑھتی ہیں؛ آخر سے آگے پہلے ایک `00` بائٹ شامل کیا جاتا ہے |
| Left, Right | ایک نِبل آگے یا پیچھے |
| Backspace | پچھلا بائٹ حذف کرتی ہے (نچلے نِبل پر ہو تو کرسر کے نیچے والا) |
| Delete | کرسر کے نیچے والا بائٹ حذف کرتی ہے |
| Up | پچھلا کنٹرول، جیسے Shift+Tab |

کوئی بھی دوسری پرنٹ ہونے والی کلید نظرانداز ہو جاتی ہے۔ Tab، Enter اور Esc ڈائیلاگ باکس کی ہیں۔ دونوں کرسر ایک دوسرے کی پیروی کرتے ہیں، اور الٹی (mirrored) اسکرین پر بھی لائن بائیں سے دائیں رہتی ہے۔

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `HexLine`](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md)، [MaskedLine](masked-line.md)
- [ڈائیلاگ باکس اور کنٹرول](../09-dialogs-and-controls.md)
