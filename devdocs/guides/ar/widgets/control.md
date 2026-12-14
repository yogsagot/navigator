<!-- source: bb334b16b18d -->
# Control

أساس كل ما يستطيع مربع الحوار أن يضع فيه لوحة المفاتيح: العرض القابل للتركيز في Turbo Vision. الصنف `Control` هو [Widget](widget.md) يأخذ التركيز ما لم يكن معطَّلا، ويستجيب لحرفه `~X~`، ويأخذ خصائصه المعلنة وسائطَ مسمّاة في المُنشئ. اشتقّ منه صنفا فرعيا لعنصر تحكم لا تملكه المكتبة.

![مربع حوار فيه عدّاد للكمية مبني على Control وزر موافق](../../en/widgets/shots/control.svg)

## في الترميز

يعلن نصف الترميز في عنصر التحكم ما يحمله؛ أما كيف يُرسم وما تفعله المفاتيح فللنصف المكتوب يدويا (`stepper.py` بجانب `stepper.nml`):

```nml
from navml.widgets.dialog.control import Control

#: A number changed with the arrows, between two bounds.
Stepper(Control):
    class default_height: 1

    #: The caption, with its ~letter~.
    property text: ""
    property value: 1
    property minimum: 0
    property maximum: 99
```

إذا وُضع في مربع حوار كان كأي عنصر تحكم: `Stepper:` مع `text: "~Q~uantity"` و`value: 3`، ويعمل فورا ترتيب Tab في مربع الحوار وحرفه و`disabled`.

## في Python

<!-- shot: 40x10 -->
```python
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.screen import Surface
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.control import Control
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import draw_caption


class Stepper(Control):
    """A number changed with the arrows, between two bounds."""

    text: str = reactive("")
    value: int = reactive(1)
    minimum: int = reactive(0)
    maximum: int = reactive(99)

    parts = ("shortcut", "value")
    default_height = 1

    def render(self, surface: Surface) -> None:
        surface.fill(0, 0, self.width, self.height, " ", self.style)
        used = draw_caption(surface, 0, 0, self.text, self.style, self.part_style("shortcut"))
        surface.draw_text(used + 1, 0, f" ◄ {self.value:>2} ► ", self.part_style("value"))

    async def on_key(self, event: KeyEvent) -> bool:
        if self.inert:
            return False
        if event.key in ("left", "-"):
            self.value = max(self.minimum, self.value - 1)
        elif event.key in ("right", "plus"):
            self.value = min(self.maximum, self.value + 1)
        else:
            return False
        return True


def example() -> Dialog:
    dialog = Dialog(title="Order", buttons="none", modal_width=34, modal_height=8)
    Stepper(parent=dialog, x=3, y=2, width=24, text="~Q~uantity", value=3, maximum=10)
    Button("~O~K", parent=dialog, x=11, y=4, width=10, height=2, default=True)
    return dialog
```

الدالة `take_declared` هي ما يجعل `Stepper(value=3)` يعمل: كل قيمة تفاعلية يعلنها الصنف وسيط مسمّى. أول عنصر تحكم في مربع الحوار يأخذ لوحة المفاتيح، ولذلك تُظهر الصورة العدّاد وعليه التركيز.

تنسّقه ورقة الأنماط باسم صنفه وأجزائه وحالاته (ومتغيرات السمة نفسها تُبقيه على مظهر مربع الحوار):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## ما يضيفه إلى Widget

| الاسم | ما هو |
|---|---|
| `accepts_focus` | سمة صنف: هل يأخذ لوحة المفاتيح لو كان مفعَّلا. قيمتها `False` في [Label](label.md). |
| `disabled` | تُخرجه من ترتيب Tab وتجعله رماديا؛ و`inert` صحيحة ما دام هو أو أحد أسلافه معطَّلا. |
| `can_focus` | مربوطة بـ `accepts_focus and not inert`: اقرأها ولا تُسند إليها. |
| `key` | ما يحرّره، بالاسم، لصفحة تملأ عناصر تحكمها وتجمع قيمها به. |
| `shortcut` | قيمة محسوبة: حرف `~letter~` من `text`، بحرف صغير، أو `""`. |
| `shortcut_match(letter)` | هل يصل إليه الحرف الآن. |
| `activate(letter)` | ما يفعله الحرف: نقل التركيز، ما لم يقل صنف فرعي أكثر من ذلك (الزر يُضغط). |
| `on_mouse_click` | ينقل التركيز عند الضغط بالزر الأيسر، ولا يستحوذ على شيء: استدعه أولا من التابع الذي يعيد تعريفه. |

يعطي `parse_shortcut("~O~K")` القيمة `("OK", 0, "o")`؛ ويرسم `shortcut_runs` و`draw_caption` تسمية مع إبراز حرفها في استدعاء واحد.

## انظر أيضا

- [`Control` في مرجع المكتبة](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md)، عنصر التحكم الذي تقوم عليه مربعات الاختيار وأزرار الراديو
- [Widget](widget.md)، و[مربعات الحوار وعناصر التحكم](../09-dialogs-and-controls.md)
