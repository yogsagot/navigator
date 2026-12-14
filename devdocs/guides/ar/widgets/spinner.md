<!-- source: b45439e2b546 -->
# Spinner

خلية واحدة تدور ما دام العمل جاريا: لعمل لا يمكن معرفة نهايته، كي لا يبدو مربع يقول *قراءة الملف* برنامجا معلَّقا. يتقدم من تلقاء نفسه، كل `interval` ميلي ثانية، ما دام على الشاشة.

![مربع يقرأ ملفا، ومؤشر دوّار يدور بجانب رسالته](../../en/widgets/shots/spinner.svg)

## في الترميز

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.spinner import Spinner

#: Work of unknown length.
ReadingBox(Dialog):
    modal_width: 34
    modal_height: 5
    title: ""
    buttons: "none"

    Spinner:
        id: spinner
        x: 9
        y: 2
        width: 1
        height: 1

    StaticText:
        x: 11
        y: 2
        width: 20
        text: "Reading file"
```

## في Python

<!-- shot: 40x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.spinner import Spinner


def example() -> Dialog:
    dialog = Dialog(title="", buttons="none", modal_width=34, modal_height=5)
    Spinner(parent=dialog, x=9, y=2, width=1, height=1)
    StaticText(parent=dialog, x=11, y=2, width=20, text="Reading file")
    return dialog
```

يبدأ الدوران حين يُركَّب ويتوقف حين يُزال: لا شيء يُبدأ أو يُوقف يدويا. اضبط `interval` على `0` لإيقافه ثابتا، أو أخفه (`visible`) حين ينتهي العمل.

## الخصائص

| الخاصية | القيمة الافتراضية | ما هي |
|---|---|---|
| `interval` | `100` | الميلي ثواني بين الإطارات؛ و`0` أو أقل يوقفه ثابتا. |
| `frame` | `0` | الإطار المعروض؛ يزداد بلا نهاية، والخلية تعرضه بباقي القسمة على طول المجموعة. |

| خاصية النمط | القيمة الافتراضية | ما هي |
|---|---|---|
| `frames` | `auto` | الأحرف التي يدور عبرها: `auto` و`dos` (`▌▀▐▄`)، أو `braille` (`⠋⠙⠹…`) أو `ascii`. |

قيمه الخاصة تُسند بعد الإنشاء (`spinner.interval = 0`)، ولا تُمرَّر وسائطَ مسمّاة.

## انظر أيضا

- [`Spinner` في مرجع المكتبة](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md) لعمل طوله معروف
- [Timer](timer.md)، الذي يعمل على الساعة نفسها
