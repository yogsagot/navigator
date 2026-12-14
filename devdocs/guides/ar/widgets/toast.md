<!-- source: 4c2eabd8dc21 -->
# Toast

كلمة عابرة: مربع صغير مؤطَّر يقول إن شيئا حدث، كأن نسخا في الخلفية انتهى، ويذهب من تلقاء نفسه بعد ثوان قليلة أو عند النقر. لا يأخذ لوحة المفاتيح أبدا ولا ينتظر جوابا؛ ولهذا الغرض استخدم [Dialog](dialog.md).

![إشعار عنوانه Copy يقول 12 files copied، في أسفل يمين الشاشة](../../en/widgets/shots/toast.svg)

## في الترميز

الإشعار يُصنع حين يحدث شيء، لذلك يُعرض من معالج بدلا من أن يُعلَن. ومع ذلك تستطيع النافذة أن تعطيه مكانا خاصا به:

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

`seconds: 0.0` يُبقي الإشعار المعلَن إلى الأبد. فالإشعار الذي يذهب من تلقاء نفسه يُزال من الشجرة، ولا يبقى للترميز ما يعرضه في المرة التالية.

## في Python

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

أضفه إلى الويدجت الذي يظهر فوقه، وعادة ما يكون الجذر: `app.root.add(toast)`. ارتفاعه وعرضه مربوطان لا مُسنَدان، وإلا جعله تخطيط الجذر بحجم الشاشة؛ واربط `x` و`y` أيضا لإبقائه في زاوية عبر تغيير الحجم. وهو يعدّ ثوانيه `seconds` منذ تركيبه، ويزيل نفسه حين تنقضي أو حين يُنقر عليه؛ أعط `gone` كائنا قابلا للاستدعاء لتعلم بذلك، كي تضمّ رصّة منها:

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

`dismiss()` يزيل واحدا في الحال.

## الخصائص

| الخاصية | القيمة الافتراضية | ما هي |
|---|---|---|
| `text` | `""` | ما يقوله، في سطر واحد. |
| `title` | `""` | على الحافة العليا، كما هو عنوان النافذة. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | مدة بقائه؛ و`0.0` أو أقل للبقاء حتى النقر. عدد عشري: `seconds=0` مرفوض. |
| `natural_width` | محسوبة | العرض الذي يودّه: النص بمسافة والإطار على كل جانب، أو مساحة العنوان. |
| `gone` | `None` | يُستدعى مع الإشعار بعد أن يذهب. |

ارتفاعه 3 صفوف. والنقر الأيسر عليه يصرفه. وألوانه ألوان قاعدة `Toast` في ورقة الأنماط، وهي ألوان التلميح في سمات Navigator.

## انظر أيضا

- [`Toast` في مرجع المكتبة](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md)، المربع الآخر الذي يأتي ويذهب من تلقاء نفسه
- [Dialog](dialog.md) لرسالة تنتظر جوابا
