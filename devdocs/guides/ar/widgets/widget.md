<!-- source: c7cb46934b2d -->
# Widget

الصنف الأساسي في navkit، وهو ما يكونه كل شيء على الشاشة: مستطيل في أبيه، له أبناء، ونمط من ورقة الأنماط، و`render` يرسمه. والويدجت الخاص بك صنف فرعي يعلن حالته حقولا `reactive` ويرسمها؛ وأي شيء يغيّر أحدها يعيد رسمه.

![ثلاثة مقاييس مستوى يرسمها ويدجت خاص بها: CPU وMemory وDisk](../../en/widgets/shots/widget.svg)

## في الترميز

المستند الذي ليس لجذره صنف أساسي، `Name:`، يُشتق من `Widget`. والترميز يبني ويدجتا من ويدجتات أخرى؛ أما الذي يرسم نفسه فيفعل ذلك في `render` في نصفه المكتوب يدويا.

```nml
from navml.widgets.dialog.static_text import StaticText

#: A status line: a message on the left, the time on the right.
StatusLine:
    class default_height: 1

    #: What it says.
    property message: ""
    #: The time, as it is shown.
    property clock: "12:00"

    style:
        fg: black
        bg: cyan

    StaticText:
        x: 1
        width: max(0, parent.width - 8)
        height: 1
        text: root.message

    StaticText:
        x: max(0, parent.width - 6)
        width: 5
        height: 1
        text: root.clock
```

## في Python

<!-- shot: 32x3 -->
```python
from navkit.reactive import reactive
from navkit.screen import Surface
from navkit.widget import Widget


class Level(Widget):
    """A caption and how full something is, as a bar."""

    caption: str = reactive("")
    value: int = reactive(0)          # out of 100

    #: The filled part of the bar, for a sheet to colour apart.
    parts = ("bar",)
    #: One row, unless whoever places it says more.
    default_height = 1

    def render(self, surface: Surface) -> None:
        room = max(0, self.width - 14)
        filled = room * min(100, max(0, self.value)) // 100
        surface.fill(0, 0, self.width, self.height, " ", self.style)
        surface.draw_text(0, 0, self.caption, self.style, 8)
        surface.fill(8, 0, filled, 1, "█", self.part_style("bar"))
        surface.fill(8 + filled, 0, room - filled, 1, "·", self.style)
        surface.draw_text(self.width - 5, 0, f"{self.value:3d}%", self.style)


def example() -> Widget:
    board = Widget()
    for row, (caption, value) in enumerate((("CPU", 37), ("Memory", 64), ("Disk", 91))):
        level = Level(parent=board)
        level.caption, level.value = caption, value
        level.pin_rect(0, row, 32, 1)
    return board
```

الصنف الفرعي العادي من `Widget` لا يأخذ إلا الوسائط المسماة الخاصة بالصنف الأساسي (الهندسة، `parent`، `inline_style`): وحقوله التفاعلية الخاصة تُسند بعد إنشائه. أما مكوّن الترميز، و[Control](control.md)، فيأخذان حقولهما وسائطَ مسماة أيضا. والـ`Widget` العادي يخطّط أبناءه داخل حجمه هو ما لم يكن جانب مربوطا: `pin_rect` يربط الجوانب الأربعة.

ورقة الأنماط تنمّط الصنف الجديد باسمه، وأجزاءه بعد `::`:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

يُرسم النص بـ`draw_text` أو `draw_runs`، ولا يُرسم خلية خلية أبدا، كي يظهر العبري والعربي بالترتيب الصحيح.

## ما يستخدمه الصنف الفرعي

| الاسم | ما هو |
|---|---|
| `x`، `y`، `width`، `height` | مكانه في الأب. اربطها (`bind(lambda w: ...)`، `pin_rect`، `pin_edges`، `fill_parent`) لتحافظ عليها. |
| `visible` | هل يُرسم هو وأبناؤه ويمكن بلوغهم. |
| `can_focus` | هل يأخذ لوحة المفاتيح؛ و`focus()` يعطيه إياها. |
| `tooltip` | ما تعرضه الفأرة حين تستقر عليه؛ و`tooltip_at(x, y)` للويدجت الذي يرسم عدة أشياء. |
| `inline_style`، `merge_style()` | تصريحاته الخاصة، فوق تصريحات ورقة الأنماط. و`style` محسوب من كليهما. |
| `parts`، `part_style(name, **states)` | القطع التي يرسمها بمظاهر خاصة بها، وكيف تبدو كل منها في حالة ما. |
| `default_height` | ارتفاعه حين لا يُعطى ارتفاع. |
| `render(surface)` | يرسمه، بإحداثياته الخاصة. |
| `mounted()`، `unmounting()` | حين ينضم إلى شجرة حية وحين يغادرها: هنا تبدأ التأثيرات والمؤقتات وتتوقف. |
| `on_key`، `on_mouse_click`، `on_<event>` | المعالجات، وكلها `async`؛ و`True` يعني أنه عولج. |
| `keys` | جدول مفاتيح، `{"ctrl+s": Save}`. |
| `add(child)`، `remove(child)` | أبناؤه. |
| `emit(event)` | يرفع حدثا إليه وإلى أسلافه. |

## انظر أيضا

- [`Widget` في مرجع المكتبة](../../../reference/navkit/widget.md#widget)
- [Control](control.md)، أساس كل ما يستطيع مربع الحوار وضع التركيز عليه
- [الويدجتات من Python](../11-widgets-from-python.md) و[أوراق الأنماط](../06-stylesheets.md)
