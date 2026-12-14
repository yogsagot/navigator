<!-- source: a743ccc0260b -->
# Modal

مربع ثابت في الوسط، مؤطَّر، يحتجز كل الإدخال حتى يُغلق: الإطار والعنوان وأيقونة الإغلاق التي لكل [Dialog](dialog.md)، بلا الأزرار والإجابة. استعمله لمربع يُظهر شيئا وتزيله الشيفرة، مثل "يرجى الانتظار"؛ واستعمل `Dialog` لكل ما يسأل.

![مربع مشروط يقول إنه يقرأ مجلدا](../../en/widgets/shots/modal.svg)

## في الترميز

```nml
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText

#: Shown while a long read runs; taken down by code.
WaitBox(Modal):
    modal_width: 40
    modal_height: 6
    title: "Please wait"
    closable: False

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Reading /usr/share..."
```

الحجم مربوط بـ `modal_width` و`modal_height`، والمربع في الوسط: اضبط هذين، لا `width` و`height` أبدا، وإلا امتد المربع على الشاشة كلها حين يُعرض.

## في Python

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

ليس للمربع المشروط `execute()`: اعرضه بـ `overlay()` الخاص بالتطبيق وأزله بـ `close()`. المفاتيح والنقرات خارجه لا تصل إلى شيء ما دام معروضا، ويعود التركيز إلى حيث كان عند إغلاقه.

```python
from navkit.widget import Widget
from navml.widgets.dialog.modal import Modal


class Reader(Widget):
    async def on_read(self, event) -> bool:
        self.wait = self.application.overlay(Modal(title="Please wait", modal_width=40, modal_height=6))
        self.spawn(self._read())
        return True

    async def _read(self) -> None:
        ...                      # the long work, on a thread
        self.wait.close()        # take the box down
```

## الخصائص

| الخاصية | القيمة الافتراضية | ما هي |
|---|---|---|
| `title` | `""` | في وسط الحافة العلوية، مع مسافة على كل جانب. |
| `modal_width`, `modal_height` | `50`, `10` | الحجم الذي يطلبه؛ ويكون في الوسط. |
| `closable` | `True` | هل تُرسم الزاوية `[■]` وهل يُغلق النقر عليها المربع. |
| `first_focus` | `None` | عنصر التحكم الذي تذهب إليه لوحة المفاتيح أولا، أو الأول في ترتيب Tab. |
| `help_topic` | `""` | ما يعرضه F1 ما دامت لوحة المفاتيح هنا. |

خصائص النمط: `border` (`double` افتراضيا) والجزآن `::title` و`::icon`. المربع المشروط يُلقي ظلا.

## المفاتيح

| المفتاح | ما يفعله |
|---|---|
| Alt+letter | ينشّط عنصر التحكم الذي تعلّم تسميته ذلك الحرف بـ `~` |

أما Tab وEsc فلـ [Dialog](dialog.md)؛ والمربع المشروط المجرد يتركهما لعناصر التحكم فيه.

## انظر أيضا

- [`Modal` في مرجع المكتبة](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md)، [Window](window.md)
- [مربعات الحوار وعناصر التحكم](../09-dialogs-and-controls.md)
