<!-- source: 9c2100ae9b4a -->
# Tooltip

المربع الذي يُعرض فيه `tooltip` الخاص بالويدجت: يضع navkit واحدا بجانب مؤشر الفأرة حين تستقر الفأرة على ويدجت له تلميح، ويزيله عند الإدخال التالي. ويعرض Shift+F11 تلميح المكان الذي فيه لوحة المفاتيح، للطرفية التي لا تُبلغ عن مؤشر مستقر ولمن لا يمد يده إلى الفأرة. أنت تعطي النص؛ والتطبيق يصنع المربع.

![مربع حوار عليه التركيز في مربع الاختيار الثاني، وتلميحه معروض تحته](../../en/widgets/shots/tooltip.svg)

## في الترميز

`tooltip` خاصية لكل ويدجت، فهو سطر واحد حيثما أُعلن الويدجت:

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

العنقود (cluster) يأخذ تلميحا لكل عنصر (`tooltips`)؛ والعنصر الذي لا تلميح له يعرض `tooltip` العنقود نفسه. والويدجت الذي لا تلميح له يعرض ما يقوله أقرب سلف له تلميح.

## في Python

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

الصورة هي Shift+F11 مضغوطا على مربع الاختيار الثاني: و`app.show_focus_tooltip()` يفعل الشيء نفسه من الشيفرة. والويدجت الذي يرسم عدة أشياء يجيب بحسب المكان، بإعادة تعريف `tooltip_at(x, y)`، ويقول أين لوحة المفاتيح بينها بـ`tooltip_anchor()`:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## المفاتيح في التلميح

السلسلة العادية تُعرض كما هي، بعلامات التلدة كلها، فلا يحتاج المسار إلى تهريب أبدا. ولإبراز مفتاح بلون `key` الخاص بالتلميح، ابنِ النص بـ`with_keys`، الذي يجعله `Markup`:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## الخصائص

| على أي ويدجت | ما هو |
|---|---|
| `tooltip` | ما تعرضه الفأرة حين تستقر عليه؛ و`""` لا شيء. |
| `tooltip_passes` | هل يترك أسلافه يجيبون حين لا يكون له تلميح خاص. `False` على شريط التمرير في القائمة. |
| `tooltip_at(x, y)` | التلميح عند نقطة بإحداثياته الخاصة: `tooltip`، ما لم يُعَد تعريفه. |
| `tooltip_anchor()` | مكان لوحة المفاتيح فيه، لـShift+F11: مؤشر الكتابة، وإلا فالزاوية. |

| على التطبيق | ما هو |
|---|---|
| `tooltip_delay` | الملّي ثوان التي يستقر فيها المؤشر قبل ظهور المربع. |
| `show_focus_tooltip()` | يعرض تلميح لوحة المفاتيح الآن؛ و`False` حيث لا يوجد تلميح. |

للويدجت `Tooltip` نفسه `text` (سطر لكل `\n`) و`anchor`، خلية مؤشر الفأرة. يضع نفسه على بعد خلية تحت المرساة ويمينها، أو يسارها أو فوقها حيث كان سيتجاوز الحافة، ويلفّ الأسطر الأعرض من الشاشة. وجزؤه `::key` يلوّن المفاتيح المذكورة في `Markup`.

## انظر أيضا

- [`Tooltip` في مرجع المكتبة](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md)، مربع يذهب من تلقاء نفسه
- [Widget](widget.md)، حيث يُعلَن `tooltip`
