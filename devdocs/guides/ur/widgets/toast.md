<!-- source: 4c2eabd8dc21 -->
# Toast

ایک گزرتی ہوئی بات: ایک چھوٹا فریم والا خانہ جو بتاتا ہے کہ کچھ ہوا، پس منظر میں ایک کاپی مکمل ہو گئی، اور چند سیکنڈ بعد یا کلک پر خود چلا جاتا ہے۔ یہ کبھی کی بورڈ نہیں لیتا اور کسی جواب کا انتظار نہیں کرتا؛ اس کے لیے [Dialog](dialog.md) استعمال کریں۔

![اسکرین کے نیچے دائیں ایک Copy عنوان والا ٹوسٹ، جو کہتا ہے 12 files copied](../../en/widgets/shots/toast.svg)

## مارک اپ میں

ٹوسٹ (toast) تب بنتا ہے جب کچھ ہوتا ہے، اس لیے اسے بیان کرنے کے بجائے ہینڈلر سے دکھایا جاتا ہے۔ پھر بھی ایک ونڈو اسے اپنی ایک جگہ دے سکتی ہے:

```nml
from navml.widgets.toast import Toast

#: A board with a toast pinned to its bottom right, shown while there is news.
Board:
    #: The last thing that happened; "" for nothing.
    property news: ""

    Toast:
        id: note
        visible: root.news != ""
        text: root.news
        title: "News"
        seconds: 0.0
        width: self.natural_width
        height: 3
        x: max(0, parent.width - self.width - 1)
        y: max(0, parent.height - 3)
```

`seconds: 0.0` بیان کیے گئے ٹوسٹ کو ہمیشہ کے لیے رکھتا ہے۔ جو ٹوسٹ خود چلا جائے وہ درخت سے ہٹا دیا جاتا، اور مارک اپ کے پاس اگلی بار دکھانے کو کچھ نہ رہتا۔

## Python میں

<!-- shot: 44x8 -->
```python
from navkit.reactive import bind
from navml.widgets.toast import Toast


def example() -> Toast:
    toast = Toast("12 files copied", title="Copy", seconds=0.0)  # 0: stays up, for the picture
    toast.height = bind(lambda t: 3)            # bound: the root sizes what it holds unless told
    toast.width = bind(lambda t: t.natural_width)
    toast.x = bind(lambda t: max(0, t.parent.width - t.width - 1) if t.parent else 0)
    toast.y = bind(lambda t: max(0, t.parent.height - t.height) if t.parent else 0)
    return toast
```

اسے اس ویجٹ میں شامل کریں جس کے اوپر یہ دکھتا ہے، عام طور پر روٹ: `app.root.add(toast)`۔ اس کی اونچائی اور چوڑائی بائنڈ کی جاتی ہیں، اسائن نہیں، ورنہ روٹ کا لے آؤٹ اسے اسکرین جتنا بڑا کر دیتا ہے؛ سائز بدلنے پر بھی اسے کونے میں رکھنے کے لیے `x` اور `y` بھی بائنڈ کریں۔ یہ اپنے `seconds` ماؤنٹ ہونے کے وقت سے گنتا ہے، اور جب وہ گزر جائیں یا اس پر کلک ہو تو خود کو ہٹا دیتا ہے؛ اس کی خبر پانے کے لیے `gone` کو ایک callable دیں، مثلاً ان کے ڈھیر کو سمیٹنے کے لیے:

```python
from navkit.reactive import bind
from navml.widgets.toast import Toast


def show(root, text):
    toast = Toast(text, title="Done")                # five seconds, then gone
    toast.height = bind(lambda t: 3)
    toast.width = bind(lambda t: t.natural_width)
    toast.x, toast.y = 1, 1
    toast.gone = lambda t: print("gone:", t.text)
    return root.add(toast)
```

`dismiss()` اسے فوراً ہٹا دیتا ہے۔

## پراپرٹیز

| پراپرٹی | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `text` | `""` | جو یہ کہتا ہے، ایک لائن پر۔ |
| `title` | `""` | اوپری کنارے پر، جیسے ونڈو کا عنوان ہوتا ہے۔ |
| `seconds` | `5.0` (`TOAST_SECONDS`) | یہ کتنی دیر رہتا ہے؛ `0.0` یا کم کا مطلب ہے کلک ہونے تک۔ ایک float: `seconds=0` رد کیا جاتا ہے۔ |
| `natural_width` | کمپیوٹڈ | یہ کتنا چوڑا ہونا چاہے گا: متن، دونوں طرف ایک اسپیس اور فریم کے ساتھ، یا عنوان کی جگہ۔ |
| `gone` | `None` | ٹوسٹ کے چلے جانے پر اسی کے ساتھ کال کیا جاتا ہے۔ |

اس کی اونچائی 3 قطاریں ہے۔ اس پر بائیں کلک اسے ہٹا دیتا ہے۔ اس کے رنگ اسٹائل شیٹ میں `Toast` اصول کے ہیں، Navigator کی تھیمز میں ٹول ٹپ کے۔

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `Toast`](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md)، دوسرا خانہ جو خود آتا اور جاتا ہے
- [Dialog](dialog.md) ایسے پیغام کے لیے جو جواب کا انتظار کرتا ہے
