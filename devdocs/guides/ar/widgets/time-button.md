<!-- source: 5f9aca1879be -->
# TimeButton

الزر `▐↓▌` بجانب سطر وقت، و`TimePicker` الذي يُسقطه: وجه ساعة صغير، الساعات والدقائق والثواني فيه جنبا إلى جنب وفوق كل منها وتحته سهم. يقرأ الزر سطره حسب `time_format`، ويفتح على ذلك الوقت (أو الآن)، ويكتب الوقت المختار عائدا بالتهجئة نفسها. و[TimeField](time-field.md) هو تسمية وسطر وهذا الزر في واحد.

![سطر وقت ومنتقيه مُسقَط على 09:30:00](../../en/widgets/shots/time-button.svg)

## في الترميز

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for
from navml.widgets.dialog.time_button import TimeButton

#: A time line and its picker, laid out by hand.
MeetingDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Meeting"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~B~egins at"
        link: hour

    MaskedLine:
        id: hour
        x: 13
        y: 2
        width: 10
        mask: mask_for("%H:%M:%S")

    TimeButton:
        id: picker
        x: 23
        y: 2
        width: 3
        height: 1
        link: hour
        time_format: "%H:%M:%S"
```

`link` يسمّي السطر الذي يقرؤه الزر ويملؤه. Alt+Down في السطر يُسقط المنتقي، كما تفعل النقرة على الزر.

## في Python

<!-- shot: 44x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for
from navml.widgets.dialog.time_button import TimeButton


def example() -> Dialog:
    dialog = Dialog(title="Meeting", modal_width=40, modal_height=8)
    hour = MaskedLine(parent=dialog, x=13, y=2, width=10, mask=mask_for("%H:%M:%S"), value="09:30:00")
    Label(parent=dialog, x=2, y=2, width=10, text="~B~egins at", link=hour)
    TimeButton(parent=dialog, x=23, y=2, width=3, height=1, link=hour, time_format="%H:%M:%S")
    return dialog
```

`button.open()` يُسقط المنتقي من الشيفرة؛ ويعيد `TimePicker`، أو `None` حين لا يستطيع السطر أخذ وقت.

## منتقي الوقت TimePicker

| خاصية `TimePicker` | القيمة الافتراضية | ما هي |
|---|---|---|
| `values` | `(0, 0, 0)` | الساعات والدقائق والثواني، بنظام 24 ساعة دائما. |
| `column` | `0` | أيها تغيّره المفاتيح: 0 أو 1 أو 2. |
| `seconds` | `True` | هل تُعرض الثواني وتُغيَّر. |
| `twelve` | `False` | هل تُعرض الساعة من 1 إلى 12، مع عمود `am`/`pm` في الآخر. |

يضبط الزر `seconds` و`twelve` من تنسيقه: `%S` يُظهر الثواني، و`%p` عمود `am`/`pm`.

## الخصائص

| الخاصية | القيمة الافتراضية | ما هي |
|---|---|---|
| `link` | `None` | السطر الذي يقرؤه الزر ويملؤه. |
| `time_format` | `"%H:%M:%S"` | كيف يهجّي السطر الوقت، بتوجيهات `strftime`. |

## المفاتيح

في السطر:

| المفتاح | ما يفعله |
|---|---|
| Alt+Down | يُسقط المنتقي |
| Up، Down | يغيّر الوقت خطوة بحسب الخانة التي تحت مؤشر الكتابة |

في المنتقي:

| المفتاح | ما يفعله |
|---|---|
| Left، Right، Tab، Shift+Tab | يختار الساعات أو الدقائق أو الثواني |
| Up، Down | يغيّر المختار بواحد، مع الالتفاف |
| PgUp، PgDn | يغيّره بعشرة |
| رقمان | يضبطانه، وينتقلان إلى التالي |
| N | الآن |
| A، P | صباحا أو مساء، على وجه الاثنتي عشرة ساعة |
| Enter | يختار: يذهب الوقت إلى السطر |
| Esc | يُغلق، تاركا السطر كما كان |

النقرة على رقم تختاره، والنقرة على `▲` أو `▼` تغيّره خطوة، وعجلة الفأرة فوق رقم تغيّر ذلك الرقم.

## انظر أيضا

- [`TimeButton` في مرجع المكتبة](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md)، [DateButton](date-button.md)، [MaskedLine](masked-line.md)
- [مربعات الحوار وعناصر التحكم](../09-dialogs-and-controls.md)
