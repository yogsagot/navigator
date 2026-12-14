<!-- source: 78e589ee2582 -->
# ProgressBar

ایک پٹی جو کام ہونے کے ساتھ بھرتی جاتی ہے: `total` میں سے `value`، DOS Navigator کے گیج حروف سے ڈرا کی گئی، مکمل حصے کے لیے `█` اور باقی کے لیے `▒`۔ اس کی لمبائی وہی ہوتی ہے جو اسے رکھنے والا کہے؛ اس کے ساتھ فیصد یا گنتی لکھنا آپ کا کام ہے۔

![فائلیں کاپی کرتا ہوا ایک ڈائیلاگ باکس، اس کی پٹی دو پانچویں بھری ہوئی اور نیچے 40%](../../en/widgets/shots/progress-bar.svg)

## مارک اپ میں

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.progress_bar import ProgressBar

#: How far a copy has got.
CopyProgress(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Copying"
    buttons: "none"

    #: Bytes copied so far, and how many there are.
    property done: 0
    property size: 0

    StaticText:
        y: 2
        anchors:
            left: 2
            right: 2
        text: "readme.txt"

    ProgressBar:
        id: bar
        y: 4
        anchors:
            left: 2
            right: 2
        value: root.done
        total: root.size

    StaticText:
        y: 5
        anchors:
            left: 2
            right: 2
        align: "center"
        text: "%d%%" % bar.percent
```

`value` اور `total` کو اس چیز سے بائنڈ کریں جو کام گنتی ہے؛ ان میں سے کوئی بھی بدلے تو پٹی دوبارہ ڈرا ہوتی ہے۔

## Python میں

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.progress_bar import ProgressBar


def example() -> Dialog:
    dialog = Dialog(title="Copying", buttons="none", modal_width=40, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=36, text="readme.txt")
    bar = ProgressBar(parent=dialog, x=2, y=4, width=36)
    bar.total = 2_000_000                     # its own values are assigned, not passed
    bar.value = 800_000                       # from the worker's progress, as it goes
    StaticText(parent=dialog, x=2, y=5, width=36, align="center", text=f"{bar.percent}%")
    return dialog
```

تھریڈ پر ہونے والا کام سادہ فیلڈز میں رپورٹ کرتا ہے؛ انہیں لوپ پر (ٹائمر سے، یا بھیجے گئے ایونٹ سے) `value` میں کاپی کریں، کبھی خود تھریڈ سے نہیں۔

## پراپرٹیز

| پراپرٹی | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `value` | `0` | کام کہاں تک پہنچا ہے۔ |
| `total` | `0` | کام کہاں تک جاتا ہے۔ `0` یا اس سے کم ایسا کام ہے جس میں کچھ نہیں، مکمل دکھایا جاتا ہے۔ |
| `fraction` | کمپیوٹڈ | کتنا ہو چکا ہے، 0 سے 1 تک۔ |
| `percent` | کمپیوٹڈ | پورا فیصد، نیچے کی طرف گول کیا ہوا: 100 صرف مکمل ہونے پر۔ |

| اسٹائل پراپرٹی | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `chars` | `dos` | حروف: `dos` (`█▒`) یا `ascii` (`#.`)۔ |
| `::done` حصہ | ویجٹ کا اسٹائل | مکمل حصہ، تاکہ اسٹائل شیٹ اسے باقی سے الگ رنگ دے سکے۔ |

اس کی اونچائی ڈیفالٹ طور پر ایک قطار ہے۔ اگر اس کا اپنا `tooltip` نہ ہو تو ماؤس اس پر ٹھہرانے سے ٹھیک ٹھیک دکھتا ہے کہ کتنا ہو چکا ہے، کتنے میں سے، اور کتنا باقی ہے۔

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `ProgressBar`](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- [Spinner](spinner.md) ایسے کام کے لیے جس کا اختتام بتایا نہ جا سکے
- [ایونٹ لوپ](../02-event-loop.md) تھریڈ سے رپورٹ کرنے کے لیے
