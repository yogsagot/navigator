<!-- source: ea6e78e6edaf -->
# DropDown

المربع الذي يُسقطه زر فوق سطر في مربع الحوار: مؤطَّر، يلقي ظلا، موضوع فوق مربع الحوار بوصفه مشروطا (modal)، ويُزال ثانية بـ Esc أو باختيار أو بنقرة خارجه. ليس ويدجت تضعه بنفسك، بل الأساس الذي تشترك فيه القوائم المنسدلة الثلاث في المكتبة -- [HistoryList](history-list.md) (قائمة)، و`Calendar` في [DateButton](date-button.md) (شهر)، و`TimePicker` في [TimeButton](time-button.md) (وجه ساعة) -- وأساس قائمة منسدلة خاصة بك.

![حقل اختيار وقائمة المستخدمين منسدلة منه فوق مربع الحوار](../../en/widgets/shots/drop-down.svg)

## في الترميز

القائمة المنسدلة لا تُعلَن أبدا: الذي يُعلَن هو الزر الذي يُسقطها. هنا يُسقط الزر `▐↓▌` في [ChoiceField](choice-field.md) قائمة `HistoryList` من خياراته `choices`:

```nml
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog

#: Give a file to another user.
OwnerDialog(Dialog):
    modal_width: 40
    modal_height: 11
    title: "Owner"

    ChoiceField:
        id: owner
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~O~wner"
        label_width: 8
        choices: ["root", "daemon", "www-data", "nobody", "backup"]
```

## في Python

<!-- shot: 46x13 -->
```python
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=40, modal_height=11)
    owner = ChoiceField(parent=dialog, x=2, y=2, width=36, label_text="~O~wner", label_width=8)
    owner.choices = ["root", "daemon", "www-data", "nobody", "backup"]
    owner.value = "www-data"
    dialog.owner = owner
    return dialog
```

يُسقطها `dialog.owner.entry.drop()` من الشيفرة، كما يفعل مفتاح أو نقرة على السطر.

## قائمة منسدلة خاصة بك

اخلط `DropDown` بعد العرض الذي هي إياه، وضعها بـ `pin_rect` بإحداثيات الشاشة، وسلّمها إلى `overlay` في التطبيق. يُزيلها `close()`:

```python
from navkit.widget import Widget
from navml.widgets.dialog.drop_down import DropDown
from navml.widgets.dialog.list_viewer import ListViewer


class ColourList(ListViewer, DropDown):
    """The sixteen colour names, dropped under a line; Enter puts one in it."""

    def __init__(self, line: Widget, **kwargs) -> None:
        super().__init__(**kwargs)
        self.line = line

    async def choose(self) -> bool:
        if self.selected is not None:
            self.line.value = self.selected
        self.close()
        return True


def drop_colours(line: Widget) -> None:
    box = ColourList(line, items=["black", "blue", "green", "cyan"])
    x, y = line.offset()
    box.pin_rect(x + line.x - 1, y + line.y + 1, line.width + 2, 6)
    line.application.overlay(box)
```

## الخصائص

| الخاصية | القيمة الافتراضية | ما هي |
|---|---|---|
| `close_on_outside_click` | `True` | هل تغلقها نقرة خارجها، كما يفعل Esc. |
| `shadow` | `True` | تلقي ظل نافذة (سمة صنف). |

هي مشروطة منذ البداية: تبقى لوحة المفاتيح فيها حتى تُغلق.

## المفاتيح

| المفتاح | ما يفعله |
|---|---|
| Esc | يغلقها دون اختيار شيء |
| Enter، النقر المزدوج | الاختيار (التابع `choose()` الخاص بالعرض) |

مفاتيح العرض نفسه تأتي أولا: `HistoryList` تتحرك بالأسهم وتبحث أثناء الكتابة.

## انظر أيضا

- [`DropDown` في مرجع المكتبة](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md)، [ChoiceField](choice-field.md)، [DateButton](date-button.md)، [TimeButton](time-button.md)
- [مربعات الحوار وعناصر التحكم](../09-dialogs-and-controls.md)
