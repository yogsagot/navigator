<!-- source: 78e589ee2582 -->
# ProgressBar

شريط يمتلئ كلما أُنجز العمل: `value` من أصل `total`، مرسوما بمحارف مقياس DOS Navigator، `█` للجزء المنجز و`▒` للباقي. وطوله ما يقوله من يضعه؛ أما النسبة المئوية أو العدد بجانبه فكتابتهما عليك.

![مربع حوار ينسخ ملفات، شريطه ممتلئ إلى خُمسيه وتحته 40%](../../en/widgets/shots/progress-bar.svg)

## في الترميز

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

اربط `value` و`total` بما يعدّ العمل؛ ويعيد الشريط الرسم كلما تغيّر أحدهما.

## في Python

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

العمل المنجز في خيط يكتب تقدّمه في حقول عادية؛ انسخها إلى `value` على الحلقة (بمؤقت، أو بحدث مُرسَل)، ولا تنسخها أبدا من الخيط نفسه.

## الخصائص

| الخاصية | القيمة الافتراضية | ما هي |
|---|---|---|
| `value` | `0` | إلى أين وصل العمل. |
| `total` | `0` | إلى أين يمتد. و`0` أو أقل عمل لا شيء فيه، ويُعرض منجزا. |
| `fraction` | محسوبة | مقدار المنجز، من 0 إلى 1. |
| `percent` | محسوبة | النسبة المئوية الصحيحة، مقرَّبة إلى الأسفل: 100 فقط عند الانتهاء. |

| خاصية النمط | القيمة الافتراضية | ما هي |
|---|---|---|
| `chars` | `dos` | المحارف: `dos` (`█▒`) أو `ascii` (`#.`). |
| الجزء `::done` | نمط الويدجت | الجزء المنجز، لتلوّنه ورقة الأنماط بمعزل عن الباقي. |

ارتفاعه الافتراضي صف واحد. وإن لم يكن له `tooltip` خاص، فإن إراحة الفأرة عليه تُظهر بالضبط كم أُنجز، ومن أصل كم، وكم تبقّى.

## انظر أيضا

- [`ProgressBar` في مرجع المكتبة](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- [Spinner](spinner.md) لعمل لا يمكن معرفة نهايته
- [حلقة الأحداث](../02-event-loop.md) للإبلاغ من خيط
