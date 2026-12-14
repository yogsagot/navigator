<!-- source: 2d50aa797923 -->
# DateButton

الزر `▐↓▌` بجانب سطر تاريخ، و`Calendar` الذي يُسقطه: `TCalendarView` من Turbo Vision مع مؤشر يختار. يقرأ الزر سطره حسب `date_format`، ويفتح على ذلك اليوم (أو اليوم الحالي)، ويكتب اليوم المختار عائدا بالتهجئة نفسها. و[DateField](date-field.md) هو تسمية وسطر وهذا الزر في واحد.

![سطر تاريخ وتقويمه مُسقَط، على مارس 2026](../../en/widgets/shots/date-button.svg)

## في الترميز

```nml
from navml.widgets.dialog.date_button import DateButton
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for

#: A date line and its calendar, laid out by hand.
StartDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Start"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~S~tarts on"
        link: day

    MaskedLine:
        id: day
        x: 13
        y: 2
        width: 12
        mask: mask_for("%d-%m-%Y")

    DateButton:
        id: picker
        x: 25
        y: 2
        width: 3
        height: 1
        link: day
        date_format: "%d-%m-%Y"
```

`link` يسمّي السطر الذي يقرؤه الزر ويملؤه. Alt+Down في السطر يُسقط التقويم، كما تفعل النقرة على الزر.

## في Python

<!-- shot: 44x22 -->
```python
from navml.widgets.dialog.date_button import DateButton
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for


def example() -> Dialog:
    dialog = Dialog(title="Start", modal_width=40, modal_height=8)
    day = MaskedLine(parent=dialog, x=13, y=2, width=12, mask=mask_for("%d-%m-%Y"), value="15-03-2026")
    Label(parent=dialog, x=2, y=2, width=10, text="~S~tarts on", link=day)
    DateButton(parent=dialog, x=25, y=2, width=3, height=1, link=day, date_format="%d-%m-%Y")
    return dialog
```

`button.open()` يُسقط التقويم من الشيفرة؛ ويعيد `Calendar`، أو `None` حين لا يستطيع السطر أخذ تاريخ.

## التقويم

يعرض التقويم شهرا: الشهر والسنة بين سهمين في الصف العلوي، وأسماء أيام الأسبوع، وستة أسابيع، وتحتها اليوم الذي تحت المؤشر مهجّى بـ `date_format` -- وهو ما سيكتبه الاختيار. تبدأ الأسابيع يوم الاثنين (`first_weekday`، أو `CalendarView.default_first_weekday` لكل تقويم). النقرة على الشهر أو السنة تُسقط قائمة بها. `CalendarView` هو الشبكة نفسها بلا إطار، لنافذة خاصة بها.

| خاصية `CalendarView` | القيمة الافتراضية | ما هي |
|---|---|---|
| `day` | `2000-01-01` | اليوم الذي تحت المؤشر؛ والشهر المعروض هو شهره. |
| `first_weekday` | `0` | يوم الأسبوع في العمود الأول: 0 هو الاثنين، و6 هو الأحد. |
| `date_format` | `""` | كيف يهجّي الصف الذي تحت الأسابيع اليوم؛ إن كان فارغا فلا صف كهذا. |
| `system` | `"gregorian"` | التقويم الذي تكون به الشبكة، مفتاح من `navml.calendars.SYSTEMS`. |
| `label` | `""` | التقويم الذي يهجّي به الصف الذي تحت الأسابيع اليوم. |
| `compact` | `False` | الأسابيع التي في الشهر فقط، والصف المهجّى تحتها مباشرة. |

## الخصائص

| الخاصية | القيمة الافتراضية | ما هي |
|---|---|---|
| `link` | `None` | السطر الذي يقرؤه الزر ويملؤه. |
| `date_format` | `"%d-%m-%Y"` | كيف يهجّي السطر التاريخ، بتوجيهات `strftime`. |

## المفاتيح

في السطر:

| المفتاح | ما يفعله |
|---|---|
| Alt+Down | يُسقط التقويم |
| Up، Down | يغيّر التاريخ خطوة بحسب الخانة التي تحت مؤشر الكتابة |

في التقويم:

| المفتاح | ما يفعله |
|---|---|
| Left، Right، Up، Down | يوم، أسبوع |
| PgUp، PgDn | شهر |
| Ctrl+PgUp، Ctrl+PgDn | سنة |
| Home، End | أول يوم في الشهر وآخره |
| T | اليوم |
| M، Y | يُسقط قائمة الأشهر أو السنوات |
| Tab، Shift+Tab | بين الأيام والشهر والسنة |
| Enter، Space | يختار اليوم: يذهب إلى السطر |
| Esc | يُغلق، تاركا السطر كما كان |

النقرة على يوم تختاره؛ والنقرة على سهم، أو عجلة الفأرة، تقلّب الشهر.

## انظر أيضا

- [`DateButton` في مرجع المكتبة](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md)، [TimeButton](time-button.md)، [MaskedLine](masked-line.md)،
  [HistoryList](history-list.md)
- [مربعات الحوار وعناصر التحكم](../09-dialogs-and-controls.md)
