<!-- source: 712ab3f62a2c -->
# HistoryList

قائمة الأسطر المكتوبة من قبل، يُسقطها فوق سطر الإدخال الزرُّ `▐↓▌` الذي بجانبه: `THistory` و`THistoryWindow` في Turbo Vision. أنت تضع الزر، وهو `History`؛ أما القائمة، `HistoryList`، فهي ما يفتحه. كل الأزرار التي تسمّي `history_id` واحدا تتشارك قائمة واحدة، تُحفظ في قاعدة البيانات بين الجلسات.

![مربع حوار "Find" وسجلّه مُسقَط فوق السطر، والمؤشر على العنصر الثاني](../../en/widgets/shots/history-list.svg)

## في الترميز

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask what to look for, offering what was looked for before.
FindDialog(Dialog):
    modal_width: 44
    modal_height: 12
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~T~ext to find"
        link: text

    InputLine:
        id: text
        x: 3
        y: 3
        anchors:
            right: 6

    History:
        link: text
        history_id: "find"
        y: 3
        width: 3
        anchors:
            right: 3
```

يأتي الزر مباشرة بعد سطره ويسمّي السطر بـ `link`. و[Field](field.md) هو عنوان وسطر وهذا الزر في واحد: يكفي `history_id: "find"` على الحقل.

## في Python

<!-- shot: 48x14 -->
```python
from navml.history import HISTORY
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    for earlier in ("TODO", "def render", "class Widget", "import asyncio"):
        HISTORY.add("find", earlier)          # newest first: "import asyncio" on top
    dialog = Dialog(title="Find", modal_width=44, modal_height=12)
    text = InputLine(parent=dialog, x=3, y=3, width=35, value="on_key")
    Label(parent=dialog, x=2, y=2, width=20, text="~T~ext to find", link=text)
    History(parent=dialog, x=38, y=3, width=3, link=text, history_id="find")
    return dialog
```

`HISTORY` هو المخزن الذي يستعمله كل زر: يضع `add(id, text)` سطرا في الأعلى (تحتفظ القائمة بعشرين، الأحدث أولا)، ويقرأ `entries(id)` قائمة منها، وينسى `remove` و`clear`. أُسقطت القائمة التي في الصورة بـ `History.open()`، كما يفعل Down في السطر. وقد سجّل أولا نص السطر نفسه، `on_key`، ولذلك تُفتح القائمة على العنصر الثاني، أي الذي قبله.

لا حاجة إلى فعل شيء آخر لتذكُّر ما يُكتب: قبول مربع الحوار يسجّل كل سطر له سجلّ، وإلغاؤه لا يسجّل شيئا. استدعِ `button.record()` لتفعل ذلك بنفسك.

### قائمة ثابتة بدلا منه

الزر الذي يُعطى `choices` يُسقطها بدلا من السجلّ: قائمة يسلّمها البرنامج، كالمستخدمين الذين يمكن أن يُعطى لهم ملف. لا يسجّل شيئا، ويُفتح على العنصر الذي يحمله السطر أصلا، والكتابة تبحث فيه.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## الخصائص

`History`، الزر:

| الخاصية | القيمة الافتراضية | ما هي |
|---|---|---|
| `link` | `None` | الـ [InputLine](input-line.md) الذي يتذكر نصه ويستبدله. |
| `history_id` | `""` | أي قائمة؛ كل الأزرار التي تسمّي المعرِّف نفسه تتشاركها. |
| `choices` | `[]` | قائمة ثابتة تُسقط بدلا من السجلّ، حين لا تكون فارغة. |

`store` هو الـ `HistoryStore` الذي يقرأ منه، وهو `HISTORY` ما لم يسلّم البرنامج غيره. والـ `HistoryList` الذي يُسقطه [ListViewer](list-viewer.md) أعرض من السطر بعمود من كل جانب، وارتفاعه ثمانية صفوف، مقصوص بحدود مربع الحوار.

## الأحداث والمفاتيح

| المفتاح | ما يفعله |
|---|---|
| Down في السطر، أو نقرة على `▐↓▌` | يسجّل السطر ويُسقط القائمة |
| Enter، النقر المزدوج | يضع العنصر في السطر، محددا كله، فتستبدله الكتابة |
| Esc | يغلق القائمة؛ ويبقى السطر كما كان |
| Del | ينسى العنصر تحت المؤشر (في السجلّ فقط) |
| الكتابة | البحث في قائمة `choices`: أول عنصر يبدأ بها |

## انظر أيضا

- [`History` و`HistoryList` في مرجع المكتبة](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md)، [InputLine](input-line.md)، [ListViewer](list-viewer.md)
- [قاعدة البيانات](../12-database.md)
