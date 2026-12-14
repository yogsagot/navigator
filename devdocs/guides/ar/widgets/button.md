<!-- source: c05477d6bb32 -->
# Button

مربع يُضغط، عليه تسمية في وسطه وظل من أنصاف الكتل: `TButton` من Turbo Vision كما يرسمه DOS Navigator. تُعلِّم `►` و`◄` الزر الذي يضغطه Enter. إذا ضُغط طلب الأمر `command` الخاص به، أو أطلق نقرة.

![مربع حوار فيه زر استعراض بجانب حقل، فوق زري موافق وإلغاء](../../en/widgets/shots/button.svg)

## في الترميز

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Pick a directory to copy into.
TargetDialog(Dialog):
    modal_width: 50
    modal_height: 10
    title: "Copy"

    Field:
        id: target
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~T~o"
        label_width: 4

    Button:
        id: browse
        x: 2
        y: 4
        width: 14
        height: 2
        text: "~B~rowse..."
        on_click: root.close("browse")
```

الزر بارتفاع صفين (وجهه وظله) وأعرض من وجهه بعمود واحد. `on_click:` معالج من سطر واحد؛ وإن لم يكن هناك سطر، تصل النقرة على ابن له `id` إلى نصف Python باسم `on_<id>_click`:

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## في Python

<!-- shot: 56x12 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=50, modal_height=10)
    target = Field(parent=dialog, x=2, y=2, width=46, label_text="~T~o", label_width=4)
    target.value = "/srv/backup/"
    Button("~B~rowse...", parent=dialog, x=2, y=4, width=14, height=2)
    return dialog
```

الزر الذي يشغّل أمرا بدل أن يطلق نقرة يأخذه في `command=`: صنف أمر أو نسخة منه، يُطلب كما يطلبه مفتاح أو عنصر قائمة.

## الخصائص

| الخاصية | القيمة الافتراضية | ما هي |
|---|---|---|
| `text` | `""` | التسمية، فيها مقطع `~A~` واحد يعلّم الحرف الذي يضغط الزر. |
| `default` | `False` | هل يضغط Enter هذا الزر من أي مكان في مربع الحوار. زر واحد لكل مربع حوار. |
| `command` | `None` | صنف أمر أو نسخة منه يُطلب عند الضغط؛ `None` تطلق نقرة بدلا منه. |
| `flat` | `False` | يُرسم بلا ظل، ووجهه يملأ المستطيل: زر صغير من صف واحد بجانب سطر. |
| `down` | `False` | هل يُرسم مضغوطا: مثبتا تحت الفأرة أو تحت Space. |

## الأحداث والمفاتيح

| الحدث | متى |
|---|---|
| `ClickEvent` (`on_click`) | عند الضغط عليه بـ Enter أو Space أو Alt+حرفه أو بنقرة، وليس له `command` |

| المفتاح | ما يفعله |
|---|---|
| Enter، Space | يضغطه؛ ينقر Space عند إفلاته |
| Alt+letter | يأخذ لوحة المفاتيح ويضغطه، من أي مكان في مربع الحوار |
| Left، Up، Right، Down | ينقل لوحة المفاتيح إلى الزر المجاور في الصف |

تأتي النقرة عند تحرير زر الفأرة فوقه. يسمّي تلميحه المفاتيح التي تضغطه.

## انظر أيضا

- [`Button` في مرجع المكتبة](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md)، [Dialog](dialog.md)
- [مربعات الحوار وعناصر التحكم](../09-dialogs-and-controls.md)، [الأحداث والأوامر والمفاتيح](../05-events-commands-keys.md)
