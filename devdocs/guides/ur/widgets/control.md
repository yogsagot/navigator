<!-- source: bb334b16b18d -->
# Control

ہر اس چیز کی بنیاد جس میں ڈائیلاگ باکس کی بورڈ دے سکتا ہے: Turbo Vision کا فوکس لینے والا ویو۔ `Control` ایک [Widget](widget.md) ہے جو فوکس لیتا ہے جب تک وہ غیر فعال نہ ہو، اپنے `~X~` حرف کا جواب دیتا ہے، اور اپنی اعلان کردہ پراپرٹیز کو کنسٹرکٹر کی ورڈز کے طور پر لیتا ہے۔ ایسے کنٹرول کے لیے جو لائبریری میں نہیں ہے، اس کی سب کلاس بنائیں۔

![ایک ڈائیلاگ باکس جس میں Control پر بنا مقدار کا اسٹیپر اور OK بٹن ہے](../../en/widgets/shots/control.svg)

## مارک اپ میں

کنٹرول کا مارک اپ والا نصف اعلان کرتا ہے کہ وہ کیا رکھتا ہے؛ وہ کیسے ڈرا ہوتا ہے اور کلیدیں کیا کرتی ہیں، یہ ہاتھ سے لکھے گئے نصف کا کام ہے (`stepper.nml` کے ساتھ `stepper.py`):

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

ڈائیلاگ باکس میں رکھا جائے تو یہ کسی بھی کنٹرول جیسا ہے: `text: "~Q~uantity"` اور `value: 3` کے ساتھ `Stepper:`، اور ڈائیلاگ باکس کی Tab ترتیب، اس کا حرف اور `disabled` فوراً کام کرتے ہیں۔

## Python میں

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

`take_declared` ہی وہ چیز ہے جس سے `Stepper(value=3)` کام کرتا ہے: کلاس جو بھی ری ایکٹو ویلیو اعلان کرتی ہے وہ ایک کی ورڈ ہے۔ ڈائیلاگ باکس کا پہلا کنٹرول کی بورڈ لیتا ہے، اس لیے تصویر میں اسٹیپر فوکس میں دکھائی دیتا ہے۔

اسٹائل شیٹ اسے اس کے کلاس نام، اس کے حصوں اور حالتوں سے اسٹائل کرتی ہے (تھیم کے اپنے ویری ایبلز اسے ڈائیلاگ باکس کی شکل میں رکھتے ہیں):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## یہ Widget میں کیا اضافہ کرتا ہے

| نام | یہ کیا ہے |
|---|---|
| `accepts_focus` | کلاس ایٹریبیوٹ: فعال ہونے پر کیا یہ کی بورڈ لے گا۔ [Label](label.md) کے لیے `False`۔ |
| `disabled` | اسے Tab ترتیب سے نکال دیتا ہے اور مدھم کر دیتا ہے؛ جب تک یہ یا اس کا کوئی پیرنٹ غیر فعال ہو، `inert` درست (true) رہتا ہے۔ |
| `can_focus` | `accepts_focus and not inert` سے بائنڈ: اسے پڑھیں، اسے ویلیو نہ دیں۔ |
| `key` | یہ کس چیز میں ترمیم کرتا ہے، نام سے، اس صفحے کے لیے جو اپنے کنٹرولز کو اسی سے ابتدائی ویلیو دیتا اور جمع کرتا ہے۔ |
| `shortcut` | کمپیوٹڈ: اس کے `text` کا `~letter~` حرف، چھوٹے حروف میں، یا `""`۔ |
| `shortcut_match(letter)` | کیا یہ حرف اس وقت اس تک پہنچتا ہے۔ |
| `activate(letter)` | حرف کیا کرتا ہے: فوکس دینا، جب تک کوئی سب کلاس اس سے زیادہ نہ کہے (بٹن دب جاتا ہے)۔ |
| `on_mouse_click` | بائیں بٹن کے دبنے پر فوکس دیتا ہے، اور کچھ اپنے نام نہیں کرتا: اوور رائیڈ میں اسے سب سے پہلے کال کریں۔ |

`parse_shortcut("~O~K")` سے `("OK", 0, "o")` ملتا ہے؛ `shortcut_runs` اور `draw_caption` کیپشن کو اس کے نمایاں حرف سمیت ایک ہی کال میں ڈرا کرتے ہیں۔

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `Control`](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md)، وہ کنٹرول جو چیک باکسز اور ریڈیو بٹنوں کے پیچھے ہے
- [Widget](widget.md)، اور [ڈائیلاگ باکس اور کنٹرول](../09-dialogs-and-controls.md)
