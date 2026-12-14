<!-- source: c7cb46934b2d -->
# Widget

کلاس پایهٔ navkit که هر چیزی روی صفحه از آن است: مستطیلی در والدش، با فرزندان، سبکی از برگهٔ سبک، و یک `render` که
آن را رسم می‌کند. ویجت خودتان زیرکلاسی است که وضعیتش را به‌صورت فیلدهای `reactive` اعلام می‌کند و آن‌ها را رسم
می‌کند؛ هر چه یکی از آن‌ها را تغییر دهد، ویجت را بازرسم می‌کند.

![سه سنجهٔ سطح که ویجتی از آنِ خودشان رسم کرده است: CPU، Memory و Disk](../../en/widgets/shots/widget.svg)

## در نشانه‌گذاری

سندی که ریشه‌اش کلاس پایه ندارد، `Name:`، از `Widget` مشتق می‌شود. نشانه‌گذاری یک ویجت را از ویجت‌های دیگر می‌سازد؛
ویجتی که خودش را رسم می‌کند این کار را در `render` نیمهٔ دست‌نویسش انجام می‌دهد.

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

## در Python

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

یک زیرکلاس سادهٔ `Widget` فقط آرگومان‌های کلیدواژه‌ای کلاس پایه را می‌گیرد (هندسه، `parent`، `inline_style`):
فیلدهای واکنشی خودش پس از ساخته شدن مقداردهی می‌شوند. یک مؤلفهٔ نشانه‌گذاری، و یک [Control](control.md)، فیلدهای
خودشان را هم به‌صورت آرگومان کلیدواژه‌ای می‌گیرند. یک `Widget` ساده فرزندانش را در اندازهٔ خودش می‌چیند مگر آنکه
یک طرف پیوند داده شده باشد: `pin_rect` هر چهار طرف را پیوند می‌دهد.

برگهٔ سبک کلاس تازه را با نامش سبک می‌دهد، و بخش‌هایش را پس از `::`:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

متن با `draw_text` یا `draw_runs` رسم می‌شود، هرگز خانه به خانه، تا عبری و عربی به ترتیب درست درآیند.

## آنچه یک زیرکلاس به کار می‌برد

| نام | چیست |
|---|---|
| `x`، `y`، `width`، `height` | جای آن در والد. برای نگه داشتنشان آن‌ها را پیوند دهید (`bind(lambda w: ...)`، `pin_rect`، `pin_edges`، `fill_parent`). |
| `visible` | اینکه خود آن و فرزندانش رسم شوند و در دسترس باشند یا نه. |
| `can_focus` | اینکه صفحه‌کلید را بگیرد یا نه؛ `focus()` آن را به ویجت می‌دهد. |
| `tooltip` | آنچه ثابت ماندن ماوس روی آن نشان می‌دهد؛ `tooltip_at(x, y)` برای ویجتی که چند چیز رسم می‌کند. |
| `inline_style`، `merge_style()` | اعلان‌های خود آن، روی اعلان‌های برگهٔ سبک. `style` از هر دو محاسبه می‌شود. |
| `parts`، `part_style(name, **states)` | قطعه‌هایی که با ظاهر خودشان رسم می‌کند، و ظاهر هر یک در یک حالت. |
| `default_height` | بلندی آن وقتی بلندی‌ای داده نشده باشد. |
| `render(surface)` | آن را رسم می‌کند، در مختصات خودش. |
| `mounted()`، `unmounting()` | وقتی به درختی زنده می‌پیوندد و از آن جدا می‌شود: اثرها و زمان‌سنج‌ها اینجا آغاز و متوقف می‌شوند. |
| `on_key`، `on_mouse_click`، `on_<event>` | گرداننده‌ها، همه `async`؛ `True` یعنی رسیدگی شد. |
| `keys` | یک جدول کلیدها، `{"ctrl+s": Save}`. |
| `add(child)`، `remove(child)` | فرزندان آن. |
| `emit(event)` | رویدادی را به آن و نیاکانش می‌فرستد. |

## همچنین ببینید

- [`Widget` در مرجع کتابخانه](../../../reference/navkit/widget.md#widget)
- [Control](control.md)، پایهٔ هر چیزی که کادر گفتگو می‌تواند فوکوس کند
- [ویجت‌ها از Python](../11-widgets-from-python.md) و [برگه‌های سبک](../06-stylesheets.md)
