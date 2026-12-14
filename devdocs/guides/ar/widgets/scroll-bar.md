<!-- source: ced21dbcbf18 -->
# ScrollBar

شريط في كل طرف منه سهم، وفيه مقبض يبيّن أين يقع عرضٌ في شيء أطول منه: `TScrollBar` في Turbo Vision. هو أداة للفأرة ولا يأخذ لوحة المفاتيح أبدا؛ فالمفاتيح للعرض الذي بجانبه. لـ [ListViewer](list-viewer.md) شريط تمرير أصلا؛ وهذه الصفحة لعرض من صنعك.

![شريط تمرير عمودي وآخر أفقي في مربع حوار](../../en/widgets/shots/scroll-bar.svg)

## في الترميز

**شريط التمرير يُطلق حدثا ولا يحرّك نفسه.** النقرة أو السحب أو العجلة تُطلق `ScrollEvent` يحمل القيمة المطلوبة؛ والمالك يقرر، ويحرّك الشريط (وعرضه) بضبط `value`:

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.scroll_bar import ScrollBar

#: A page of a long text, and the bar beside it.
PageDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Page"

    ScrollBar:
        id: bar
        y: 1
        width: 1
        height: 7
        anchors:
            right: 1
        maximum: 100
        page: 10
        on_scroll: bar.value = event.value
```

القيمة `value` المربوطة (`value: parent.top`) هي الشكل المعتاد: فيحرّك المعالج بدلا منها ما رُبطت به.

## في Python

<!-- shot: 44x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.scroll_bar import ScrollBar, ScrollEvent


def example() -> Dialog:
    dialog = Dialog(title="Page", modal_width=40, modal_height=12)
    down = ScrollBar(parent=dialog, x=37, y=1, width=1, height=7, maximum=100, value=40, page=10)
    ScrollBar(parent=dialog, x=2, y=5, width=30, height=1, orientation="horizontal", maximum=100, value=75, page=10)

    async def scrolled(event: ScrollEvent) -> bool:
        down.value = event.value      # the owner decides; the bar does not move itself
        return True

    down.on_scroll = scrolled
    return dialog
```

يطلب `await bar.scroll_to(value)` الشيء نفسه من الشيفرة: يُطلق الحدث، ولا يحرّك شيئا.

## الخصائص

| الخاصية | القيمة الافتراضية | ما هي |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` أو `horizontal`. |
| `value` | `0` | أين يبدأ العرض، من 0 إلى `maximum`. |
| `maximum` | `0` | أكبر `value`. الصفر: لا شيء يُمرَّر، مسار كامل بلا مقبض. |
| `page` | `1` | مقدار ما تحرّكه نقرة على المسار، وطول المقبض المرسوم. |
| `step` | `1` | مقدار ما تحرّكه نقرة على سهم. |

| خاصية النمط | القيمة الافتراضية | ما هي |
|---|---|---|
| `chars` | ما للطرفية | الحروف التي تُرسم منها الأسهم والمسار والمقبض. |

أجزاؤه `arrow` و`thumb`، لتلوّنها ورقة الأنماط بمعزل عن المسار.

## الأحداث والفأرة

| الحدث | يحمل | متى |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: أين طلب المستخدم الذهاب | نقرة، أو سحب المقبض، أو العجلة |

- الضغط على سهم يحرّك بمقدار `step`، وعلى المسار بمقدار `page`، وكلاهما يتكرر ما دام الزر مضغوطا فوق الجزء المضغوط.
- الضغط على المقبض يسحبه: يأخذ الشريط الفأرة حتى الإفلات.
- تحرّك العجلة ثلاث خطوات لكل درجة.

## انظر أيضا

- [`ScrollBar` في مرجع المكتبة](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md)، [TreeView](tree-view.md)
- [الأحداث والأوامر والمفاتيح](../05-events-commands-keys.md)
