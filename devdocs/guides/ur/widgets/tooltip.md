<!-- source: 9c2100ae9b4a -->
# Tooltip

وہ خانہ جس میں ویجٹ کا `tooltip` دکھایا جاتا ہے: جب ماؤس کسی ایسے ویجٹ پر ٹھہر جائے جس کا ٹول ٹپ ہو تو navkit پوائنٹر کے پاس ایک خانہ دکھاتا ہے، اور اگلے ان پٹ پر اسے ہٹا دیتا ہے۔ Shift+F11 وہاں کا ٹول ٹپ دکھاتی ہے جہاں کی بورڈ ہے، اس ٹرمینل کے لیے جو ٹھہرے ہوئے پوائنٹر کی اطلاع نہیں دیتا اور اس کے لیے جو ماؤس کی طرف ہاتھ نہیں بڑھاتا۔ متن آپ دیتے ہیں؛ خانہ ایپلیکیشن بناتی ہے۔

![ایک ڈائیلاگ باکس جس کے دوسرے چیک باکس پر فوکس ہے، اس کا ٹول ٹپ اس کے نیچے دکھایا گیا](../../en/widgets/shots/tooltip.svg)

## مارک اپ میں

`tooltip` ہر ویجٹ کی پراپرٹی ہے، اس لیے جہاں بھی ویجٹ بیان کیا جائے یہ ایک لائن ہے:

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: Copy's options, each explained by a tooltip.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 9
    title: "Copy"
    buttons: "ok"

    CheckBoxes:
        x: 3
        y: 2
        width: 34
        height: 2
        items: ["~K~eep dates", "Copy ~a~ccess rights"]
        tooltips: ["The copy gets the original's times", "Owner, group and mode as the original's"]
        tooltip: "How the copies are made"
```

کلسٹر ہر آئٹم کا ایک ٹول ٹپ لیتا ہے (`tooltips`)؛ جس آئٹم کا ٹول ٹپ نہ ہو وہ کلسٹر کا اپنا `tooltip` دکھاتا ہے۔ جس ویجٹ کا کوئی ٹول ٹپ نہ ہو وہ وہی دکھاتا ہے جو قریب ترین ٹول ٹپ والا آباؤ ویجٹ کہتا ہے۔

## Python میں

<!-- shot: 60x11 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="ok", modal_width=40, modal_height=9)
    options = CheckBoxes(parent=dialog, x=3, y=2, width=34, height=2,
                         items=["~K~eep dates", "Copy ~a~ccess rights"])
    options.tooltips = ["The copy gets the original's times", "Owner, group and mode as the original's"]
    options.tooltip = "How the copies are made"
    return dialog
```

تصویر دوسرے چیک باکس پر Shift+F11 دبانے کی ہے: `app.show_focus_tooltip()` کوڈ سے یہی کرتا ہے۔ جو ویجٹ کئی چیزیں ڈرا کرتا ہے وہ جگہ کے حساب سے جواب دیتا ہے، `tooltip_at(x, y)` کو اوور رائیڈ کر کے، اور `tooltip_anchor()` سے بتاتا ہے کہ ان میں کی بورڈ کہاں ہے:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## ٹول ٹپ میں کلیدیں

سادہ اسٹرنگ جیسی ہے ویسی دکھائی جاتی ہے، ٹلڈز سمیت، اس لیے کسی پاتھ کو کبھی ایسکیپ کرنے کی ضرورت نہیں پڑتی۔ کسی کلید کو ٹول ٹپ کے `key` رنگ میں الگ دکھانے کے لیے متن `with_keys` سے بنائیں، جو اسے `Markup` بنا دیتا ہے:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## پراپرٹیز

| کسی بھی ویجٹ پر | یہ کیا ہے |
|---|---|
| `tooltip` | ماؤس اس پر ٹھہرے تو کیا دکھتا ہے؛ کچھ نہیں کے لیے `""`۔ |
| `tooltip_passes` | آیا اپنا ٹول ٹپ نہ ہونے پر یہ اپنے آباؤ ویجٹس کو جواب دینے دیتا ہے۔ فہرست کے اسکرول بار پر `False`۔ |
| `tooltip_at(x, y)` | اس کے اپنے کوآرڈینیٹس میں کسی نقطے کا ٹول ٹپ: `tooltip`، جب تک اوور رائیڈ نہ ہو۔ |
| `tooltip_anchor()` | Shift+F11 کے لیے، اس میں کی بورڈ کہاں ہے: کیریٹ، ورنہ کونا۔ |

| ایپلیکیشن پر | یہ کیا ہے |
|---|---|
| `tooltip_delay` | خانہ دکھنے سے پہلے پوائنٹر کتنے ملی سیکنڈ ٹھہرے۔ |
| `show_focus_tooltip()` | کی بورڈ والا ٹول ٹپ ابھی دکھاتا ہے؛ جہاں کوئی نہ ہو وہاں `False`۔ |

خود `Tooltip` ویجٹ کے پاس `text` (ہر لائن کے لیے ایک `\n`) اور `anchor`، پوائنٹر کا سیل، ہوتے ہیں۔ یہ خود کو anchor سے ایک سیل نیچے اور دائیں رکھتا ہے، یا جہاں یہ کنارے سے باہر جاتا وہاں اس کے بائیں یا اوپر، اور اسکرین سے چوڑی لائنوں کو لپیٹ دیتا ہے۔ اس کا `::key` حصہ `Markup` میں نام دی گئی کلیدوں کو رنگ دیتا ہے۔

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `Tooltip`](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md)، ایک خانہ جو خود چلا جاتا ہے
- [Widget](widget.md)، جہاں `tooltip` بیان کیا گیا ہے
