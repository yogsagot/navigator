<!-- source: c7cb46934b2d -->
# Widget

navkit کی بیس کلاس، جو اسکرین پر موجود ہر چیز ہے: اپنے پیرنٹ میں ایک مستطیل، چائلڈز کے ساتھ، اسٹائل شیٹ سے ایک اسٹائل، اور ایک `render` جو اسے ڈرا کرتا ہے۔ آپ کا اپنا ویجٹ ایک سب کلاس ہے جو اپنی حالت کو `reactive` فیلڈز کے طور پر بیان کرتی ہے اور انہیں ڈرا کرتی ہے؛ جو چیز ان میں سے کسی کو بدلے وہ اسے دوبارہ ڈرا کرتی ہے۔

![اپنے بنائے ہوئے ویجٹ سے ڈرا کیے گئے تین سطح میٹر: CPU، Memory اور Disk](../../en/widgets/shots/widget.svg)

## مارک اپ میں

جس دستاویز کے روٹ کی کوئی بیس نہ ہو، `Name:`، وہ `Widget` سے نکلتی ہے۔ مارک اپ دوسرے ویجٹس سے ایک ویجٹ بناتا ہے؛ جو ویجٹ خود کو ڈرا کرتا ہے وہ یہ اپنے ہاتھ سے لکھے گئے نصف کے `render` میں کرتا ہے۔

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

## Python میں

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

سادہ `Widget` سب کلاس صرف بیس کلاس کے کی ورڈز لیتی ہے (جیومیٹری، `parent`، `inline_style`): اس کے اپنے ری ایکٹو فیلڈز اسے بنانے کے بعد اسائن کیے جاتے ہیں۔ مارک اپ کمپوننٹ، اور [Control](control.md)، اپنے فیلڈز بھی کی ورڈز کے طور پر لیتے ہیں۔ سادہ `Widget` اپنے چائلڈز کو اپنے سائز میں پھیلا دیتا ہے جب تک کوئی کنارہ بائنڈ نہ ہو: `pin_rect` چاروں کو بائنڈ کرتا ہے۔

اسٹائل شیٹ نئی کلاس کو اس کے نام سے اسٹائل کرتی ہے، اور اس کے حصوں کو `::` کے بعد:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

متن `draw_text` یا `draw_runs` سے ڈرا ہوتا ہے، کبھی ایک ایک سیل کر کے نہیں، تاکہ عبرانی اور عربی درست ترتیب میں آئیں۔

## سب کلاس کیا استعمال کرتی ہے

| نام | یہ کیا ہے |
|---|---|
| `x`, `y`, `width`, `height` | پیرنٹ میں اس کی جگہ۔ انہیں برقرار رکھنے کے لیے بائنڈ کریں (`bind(lambda w: ...)`، `pin_rect`، `pin_edges`، `fill_parent`)۔ |
| `visible` | آیا یہ اور اس کے چائلڈز ڈرا کیے جاتے اور ان تک پہنچا جاتا ہے۔ |
| `can_focus` | آیا یہ کی بورڈ لیتا ہے؛ `focus()` اسے دیتا ہے۔ |
| `tooltip` | ماؤس اس پر ٹھہرے تو کیا دکھتا ہے؛ کئی چیزیں ڈرا کرنے والے ویجٹ کے لیے `tooltip_at(x, y)`۔ |
| `inline_style`, `merge_style()` | اس کے اپنے ڈیکلریشنز، اسٹائل شیٹ والوں کے اوپر۔ `style` دونوں سے کمپیوٹ ہوتا ہے۔ |
| `parts`, `part_style(name, **states)` | وہ ٹکڑے جنہیں یہ اپنی الگ شکل میں ڈرا کرتا ہے، اور ہر ایک کسی حالت میں کیسا دکھتا ہے۔ |
| `default_height` | اونچائی جب کوئی نہ دی جائے۔ |
| `render(surface)` | اسے ڈرا کرتا ہے، اس کے اپنے کوآرڈینیٹس میں۔ |
| `mounted()`, `unmounting()` | جب یہ زندہ درخت میں شامل ہوتا ہے اور اسے چھوڑتا ہے: ایفیکٹس اور ٹائمرز یہیں شروع اور بند ہوتے ہیں۔ |
| `on_key`, `on_mouse_click`, `on_<event>` | ہینڈلرز، سب `async`؛ `True` کا مطلب ہے سنبھال لیا گیا۔ |
| `keys` | ایک کلیدی جدول، `{"ctrl+s": Save}`۔ |
| `add(child)`, `remove(child)` | اس کے چائلڈز۔ |
| `emit(event)` | ایک ایونٹ اسے اور اس کے آباؤ ویجٹس کو بھیجتا ہے۔ |

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `Widget`](../../../reference/navkit/widget.md#widget)
- [Control](control.md)، ہر اس چیز کی بیس جس پر ڈائیلاگ باکس فوکس کر سکتا ہے
- [Python سے ویجٹس](../11-widgets-from-python.md) اور [اسٹائل شیٹس](../06-stylesheets.md)
