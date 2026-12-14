<!-- source: bb334b16b18d -->
# Control

پایهٔ هر چیزی که یک کادر گفتگو می‌تواند صفحه‌کلید را به آن بدهد: نمای فوکوس‌پذیر Turbo Vision. یک `Control` یک [Widget](widget.md) است که فوکوس می‌گیرد مگر آنکه غیرفعال باشد، به حرف `~X~` خود پاسخ می‌دهد و ویژگی‌های اعلام‌شده‌اش را به‌صورت آرگومان کلیدواژه‌ای سازنده می‌پذیرد. برای کنترلی که کتابخانه ندارد، از آن زیرکلاس بسازید.

![یک کادر گفتگو با شمارندهٔ تعداد که بر پایهٔ Control ساخته شده، و یک دکمهٔ OK](../../en/widgets/shots/control.svg)

## در نشانه‌گذاری

نیمهٔ نشانه‌گذاری یک کنترل اعلام می‌کند که چه چیزی را نگه می‌دارد؛ اینکه چگونه رسم می‌شود و کلیدها چه می‌کنند کار نیمهٔ دست‌نویس است (`stepper.py` کنار `stepper.nml`):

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

اگر در یک کادر گفتگو قرار گیرد، مانند هر کنترل دیگری است: `Stepper:` با `text: "~Q~uantity"` و `value: 3`، و ترتیب `Tab` کادر گفتگو، حرف آن و `disabled` بی‌درنگ کار می‌کنند.

## در Python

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

`take_declared` همان چیزی است که `Stepper(value=3)` را ممکن می‌کند: هر مقدار واکنشی که کلاس اعلام می‌کند یک آرگومان کلیدواژه‌ای است. نخستین کنترل کادر گفتگو صفحه‌کلید را می‌گیرد، از این رو تصویر شمارنده را در حالت فوکوس نشان می‌دهد.

یک برگهٔ سبک آن را با نام کلاسش، بخش‌ها و حالت‌هایش سبک‌دهی می‌کند (متغیرهای خود پوسته آن را هم‌شکل کادر گفتگو نگه می‌دارند):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## آنچه به Widget می‌افزاید

| نام | چیست |
|---|---|
| `accepts_focus` | صفت کلاس: اینکه اگر فعال باشد صفحه‌کلید را می‌گیرد یا نه. برای یک [Label](label.md) برابر `False` است. |
| `disabled` | آن را از ترتیب `Tab` بیرون می‌برد و خاکستری‌اش می‌کند؛ `inert` تا وقتی خودش یا یکی از نیاکانش غیرفعال است درست است. |
| `can_focus` | به `accepts_focus and not inert` پیوند خورده است: آن را بخوانید، به آن مقدار ندهید. |
| `key` | آنچه ویرایش می‌کند، به نام، برای صفحه‌ای که کنترل‌هایش را با آن مقداردهی اولیه و گردآوری می‌کند. |
| `shortcut` | محاسبه‌شده: حرف `~letter~` از `text` آن، با حروف کوچک، یا `""`. |
| `shortcut_match(letter)` | اینکه حرف اکنون به آن می‌رسد یا نه. |
| `activate(letter)` | آنچه حرف انجام می‌دهد: فوکوس دادن، مگر آنکه زیرکلاس چیز بیشتری بگوید (یک دکمه فشرده می‌شود). |
| `on_mouse_click` | با فشار دکمهٔ چپ فوکوس می‌گیرد و رویداد را از آن خود نمی‌کند: در بازنویسی، نخست آن را فراخوانی کنید. |

`parse_shortcut("~O~K")` مقدار `("OK", 0, "o")` را می‌دهد؛ `shortcut_runs` و `draw_caption` یک عنوان را با حرف برجسته‌اش در یک فراخوانی رسم می‌کنند.

## همچنین ببینید

- [`Control` در مرجع کتابخانه](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md)، کنترلی که پشت جعبه‌های انتخاب و دکمه‌های رادیویی است
- [Widget](widget.md)، و [کادرهای گفتگو و کنترل‌ها](../09-dialogs-and-controls.md)
