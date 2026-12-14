<!-- source: 712ab3f62a2c -->
# HistoryList

پہلے ٹائپ کی گئی لائنوں کی فہرست، جو ان پٹ لائن کے اوپر اس کے ساتھ والے `▐↓▌` بٹن سے کھلتی ہے: Turbo Vision کے `THistory` اور `THistoryWindow`۔ آپ بٹن رکھتے ہیں، یعنی ایک `History`؛ فہرست، یعنی ایک `HistoryList`، وہ ہے جو یہ کھولتا ہے۔ ایک ہی `history_id` کا نام دینے والے تمام بٹن ایک ہی فہرست بانٹتے ہیں، جو سیشنز کے درمیان ڈیٹا بیس میں محفوظ رہتی ہے۔

![ایک "Find" ڈائیلاگ باکس جس کی ہسٹری لائن کے اوپر کھلی ہوئی ہے، کرسر دوسرے آئٹم پر](../../en/widgets/shots/history-list.svg)

## مارک اپ میں

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask what to look for, offering what was looked for before.
FindDialog(Dialog):
    modal_width: 44
    modal_height: 12
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~T~ext to find"
        link: text

    InputLine:
        id: text
        x: 3
        y: 3
        anchors:
            right: 6

    History:
        link: text
        history_id: "find"
        y: 3
        width: 3
        anchors:
            right: 3
```

بٹن اپنی لائن کے فوراً بعد آتا ہے اور `link` کے ذریعے لائن کا نام لیتا ہے۔ [Field](field.md) ایک ہی چیز میں کیپشن، لائن اور یہ بٹن ہے: فیلڈ پر `history_id: "find"` لکھنا ہی کافی ہے۔

## Python میں

<!-- shot: 48x14 -->
```python
from navml.history import HISTORY
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    for earlier in ("TODO", "def render", "class Widget", "import asyncio"):
        HISTORY.add("find", earlier)          # newest first: "import asyncio" on top
    dialog = Dialog(title="Find", modal_width=44, modal_height=12)
    text = InputLine(parent=dialog, x=3, y=3, width=35, value="on_key")
    Label(parent=dialog, x=2, y=2, width=20, text="~T~ext to find", link=text)
    History(parent=dialog, x=38, y=3, width=3, link=text, history_id="find")
    return dialog
```

`HISTORY` وہ اسٹور ہے جسے ہر بٹن استعمال کرتا ہے: `add(id, text)` ایک لائن سب سے اوپر رکھتا ہے (ایک فہرست بیس لائنیں رکھتی ہے، سب سے نئی پہلے)، `entries(id)` ایک فہرست واپس پڑھتا ہے، `remove` اور `clear` بھلا دیتے ہیں۔ تصویر کی فہرست `History.open()` سے کھولی گئی تھی، جیسے لائن میں Down کرتی ہے۔ اس نے پہلے لائن کا اپنا `on_key` محفوظ کیا، اس لیے فہرست دوسرے آئٹم پر کھلتی ہے، یعنی اس سے پہلے والے پر۔

ٹائپ کی گئی چیز یاد رکھنے کے لیے مزید کچھ نہیں کرنا پڑتا: ڈائیلاگ باکس قبول کرنے سے ہسٹری والی ہر لائن محفوظ ہو جاتی ہے، اور اسے منسوخ کرنے سے کچھ محفوظ نہیں ہوتا۔ یہ خود کرنے کے لیے `button.record()` کال کریں۔

### اس کے بجائے ایک مقررہ فہرست

جس بٹن کو `choices` دیے جائیں وہ ہسٹری کے بجائے انہیں کھولتا ہے: ایک فہرست جو پروگرام دیتا ہے، جیسے وہ صارفین جنہیں کوئی فائل دی جا سکتی ہے۔ یہ کچھ محفوظ نہیں کرتا، اس آئٹم پر کھلتا ہے جو لائن میں پہلے سے ہے، اور ٹائپ کرنے سے اس میں تلاش ہوتی ہے۔

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## پراپرٹیز

`History`، یعنی بٹن:

| پراپرٹی | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `link` | `None` | وہ [InputLine](input-line.md) جس کا متن یہ یاد رکھتا اور بدلتا ہے۔ |
| `history_id` | `""` | کون سی فہرست؛ ایک ہی id کا نام دینے والے تمام بٹن اسے بانٹتے ہیں۔ |
| `choices` | `[]` | ہسٹری کے بجائے کھولنے کے لیے ایک مقررہ فہرست، جب خالی نہ ہو۔ |

`store` وہ `HistoryStore` ہے جسے یہ پڑھتا ہے، `HISTORY`، جب تک پروگرام کوئی اور نہ دے۔ جو `HistoryList` یہ کھولتا ہے وہ ایک [ListViewer](list-viewer.md) ہے جو ہر طرف لائن سے ایک کالم چوڑا اور آٹھ قطار اونچا ہوتا ہے، ڈائیلاگ باکس کی حد تک کٹا ہوا۔

## ایونٹس اور کلیدیں

| کلید | یہ کیا کرتی ہے |
|---|---|
| لائن میں Down، یا `▐↓▌` پر کلک | لائن محفوظ کرتی ہے اور فہرست کھولتی ہے |
| Enter، ڈبل کلک | آئٹم کو لائن میں رکھتے ہیں، پورا منتخب، تاکہ ٹائپ کرنا اسے بدل دے |
| Esc | فہرست بند کرتی ہے؛ لائن جیسی تھی ویسی رہتی ہے |
| Del | کرسر کے نیچے والا آئٹم بھلا دیتی ہے (صرف ہسٹری میں) |
| ٹائپ کرنا | `choices` والی فہرست میں تلاش: پہلا آئٹم جو اسی طرح شروع ہو |

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `History` اور `HistoryList`](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md)، [InputLine](input-line.md)، [ListViewer](list-viewer.md)
- [ڈیٹا بیس](../12-database.md)
