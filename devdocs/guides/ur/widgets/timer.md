<!-- source: 2693d2f09389 -->
# Timer

ایک نظر نہ آنے والا ویجٹ جو ہر `interval` ملی سیکنڈ پر ایک `TimerEvent` بھیجتا ہے، تاکہ جس ویجٹ میں یہ رکھا ہو وہ اسے `on_timer` کے طور پر سنبھالے۔ یہ کچھ ڈرا نہیں کرتا اور کوئی جگہ نہیں لیتا: اسے کسی درخت میں رکھ دیں اور جب تک یہ ماؤنٹ ہو، ٹک ٹک کرتا رہتا ہے۔

![ایک ڈائیلاگ باکس جو بتاتا ہے کہ یہ 10 سیکنڈ میں بند ہو جائے گا، اس کا متن ایک ٹائمر تازہ رکھتا ہے](../../en/widgets/shots/timer.svg)

## مارک اپ میں

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.timer import Timer

#: Says it is closing, and counts down to it.
ClosingSoon(Dialog):
    modal_width: 36
    modal_height: 8
    title: "Update"
    buttons: "ok"

    #: Seconds before it goes.
    property left: 10

    StaticText:
        y: 2
        anchors:
            left: 2
            right: 2
        align: "center"
        text: "Closing in %d seconds" % root.left

    Timer:
        interval: 1000
        on_timer: root.left = max(0, root.left - 1)
```

ٹائمر ایک پراپرٹی بدلتا ہے، اور اس سے بائنڈ کیا گیا متن اس کی پیروی کرتا ہے۔ مارک اپ میں `on_timer:` سطر ایک اسٹیٹمنٹ ہے جو ہر ٹک پر چلتی ہے؛ اس کے بجائے کسی میتھڈ کا نام دینے کے لیے ٹائمر کو ایک `id` دیں اور ہاتھ سے لکھے گئے نصف میں `on_<id>_timer` لکھیں۔

## Python میں

<!-- shot: 42x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.timer import Timer


class ClosingSoon(Dialog):
    def __init__(self, seconds: int = 10, **kwargs):
        super().__init__(title="Update", buttons="ok", modal_width=36, modal_height=8, **kwargs)
        self.left = seconds
        self.line = StaticText(parent=self, x=2, y=2, width=32, align="center")
        self.timer = Timer(parent=self)
        self.show()

    def show(self) -> None:
        self.line.text = f"Closing in {self.left} seconds"

    async def on_timer(self, event) -> bool:
        self.left = max(0, self.left - 1)
        self.show()
        return True


def example() -> ClosingSoon:
    return ClosingSoon()
```

`TimerEvent` کسی بھی بھیجے گئے ایونٹ کی طرح ٹائمر سے باہر کی طرف جاتا ہے، اس لیے `on_timer` والا قریب ترین ویجٹ اسے پاتا ہے؛ یہ بتانے کے لیے کہ اسے سنبھال لیا گیا، `True` لوٹائیں۔ ٹک ایونٹ قطار کے ذریعے پہنچایا جاتا ہے، اس لیے ہینڈلر کسی کلید کے ہینڈلر کی طرح ایک بیچ میں چلتا ہے، اور جو کچھ یہ بدلتا ہے وہ اگلے فریم میں ڈرا ہوتا ہے۔

## پراپرٹیز

| پراپرٹی | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `interval` | `1000` | ایونٹس کے درمیان ملی سیکنڈ۔ `0` یا اس سے کم اسے روک دیتا ہے؛ تبدیلی گنتی پھر سے شروع کرتی ہے۔ |

| ایونٹ | ہینڈلر | ساتھ کیا لاتا ہے |
|---|---|---|
| `TimerEvent` | `on_timer` | کچھ نہیں۔ |

یہ صرف ماؤنٹ ہونے کے دوران گنتا ہے: جب سے یہ کسی چلتے ہوئے درخت میں شامل ہو، یا پہلے ماؤنٹ کیے گئے درخت کے لیے ایپلیکیشن شروع ہونے سے، اس کے ہٹائے جانے تک۔ اسے واپس رکھنے سے نئی گنتی شروع ہوتی ہے۔ اس کی گھڑی ایپلیکیشن کا `call_every` ہے؛ جس دہرائے جانے والے کام کو کسی ویجٹ کی ضرورت نہ ہو، اس کے لیے اسے براہ راست استعمال کریں۔

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `Timer`](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md)، جو اسی گھڑی پر گھومتا ہے
- [ایونٹس، کمانڈز اور کلیدیں](../05-events-commands-keys.md)، یہ جاننے کے لیے کہ بھیجا گیا ایونٹ کیسے سفر کرتا ہے
