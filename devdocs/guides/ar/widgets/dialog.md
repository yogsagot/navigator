<!-- source: 1cf80c3f3072 -->
# Dialog

مربع مؤطَّر، في الوسط، مشروط (modal)، فيه صف من الأزرار ويعيد إجابة: `TDialog` في Turbo Vision. كل عنصر تحكم آخر في هذا المعرض يعيش عادة في واحد منها. مربع الحوار هو [Modal](modal.md) له أزرار.

![مربع حوار يسأل هل يُحذف ملف، فيه الزران Yes وNo](../../en/widgets/shots/dialog.svg)

## في الترميز

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Ask before erasing a file.
EraseDialog(Dialog):
    modal_width: 44
    modal_height: 10
    title: "Erase"
    buttons: "yes-no"
    help_topic: "file-operations.md#erase"

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Erase readme.txt?"

    CheckBoxes:
        id: options
        x: 2
        y: 4
        height: 1
        anchors:
            right: 2
        items: ["~W~ipe the contents first"]
```

## في Python

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="Erase", buttons="yes-no", modal_width=44, modal_height=10)
    StaticText(parent=dialog, x=2, y=2, width=40, text="Erase readme.txt?")
    CheckBoxes(parent=dialog, x=2, y=4, width=40, height=1, items=["~W~ipe the contents first"])
    return dialog
```

## تشغيله وقراءة الإجابة

يعرض `execute(app)` مربع الحوار ويجيب حين يُغلق. لا ينتظره المعالج أبدا بـ await: بل يبدأ مهمة تنتظره، وإلا وقعت حلقة الإطارات في جمود (deadlock).

```python
from navkit.widget import Widget
from navml.widgets.dialog.dialog import Dialog


class Files(Widget):
    async def on_erase(self, event) -> bool:
        self.spawn(self._erase())            # start it; do not await it here
        return True

    async def _erase(self) -> None:
        dialog = Dialog(title="Erase", prompt="Erase readme.txt?", buttons="yes-no")
        if await dialog.execute(self.application):
            ...                              # Yes
```

ما يجيب به يتوقف على صف الأزرار؛ وزر OK يجيب بما يعيده `accept()`:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## الخصائص

| الخاصية | القيمة الافتراضية | ما هي |
|---|---|---|
| `title` | `""` | العنوان على الحافة العليا. |
| `buttons` | `"ok-cancel"` | الصف: `ok` أو `ok-cancel` أو `ok-cancel-help` أو `yes-no` أو `yes-no-cancel` أو `none`. |
| `prompt` | `""` | سطر نص فوق الأزرار. |
| `modal_width`، `modal_height` | `50`، `10` | الحجم الذي يطلبه؛ ويوضع في الوسط. |
| `first_focus` | `None` | عنصر التحكم الذي تذهب إليه لوحة المفاتيح أولا. |
| `help_topic` | `""` | ما يعرضه F1 ما دامت لوحة المفاتيح هنا. |
| `closable` | `True` | هل تُرسم الزاوية `[■]` وهل تغلقه. |
| `close_on_outside_click` | `False` | هل تلغيه نقرة خارجه، كما يفعل Esc. |
| `buttons_row` | صفه الخاص | أزرار مربع الحوار نفسه، الأخيرة في ترتيب Tab؛ اسرد أزرارك أنت مع `buttons: "none"`. |

| الإجابة | الصف |
|---|---|
| `accept()` / `None` | OK / Cancel أو Esc |
| `True` / `False` / `None` | Yes / No / Cancel أو Esc |

## المفاتيح

| المفتاح | ما يفعله |
|---|---|
| Tab، Shift+Tab | عنصر التحكم التالي أو السابق؛ وأزرار مربع الحوار تأتي أخيرا |
| Alt+حرف | عنصر التحكم الذي يعلِّم عنوانه ذلك الحرف بـ `~` |
| Enter | الزر الافتراضي (OK، Yes) |
| Esc | الإلغاء: يجيب مربع الحوار بـ `None` |

## انظر أيضا

- [`Dialog` في مرجع المكتبة](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md)، [ButtonRow](button-row.md)، [GroupBox](group-box.md)
- [مربعات الحوار وعناصر التحكم](../09-dialogs-and-controls.md)
