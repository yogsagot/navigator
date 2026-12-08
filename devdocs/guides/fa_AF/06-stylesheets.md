<!-- source: 315cf2589486 -->
# برگه‌های سبک

رنگ‌ها هرگز در کد نوشته نمی‌شوند. یک ویجت با `self.style` یا `self.part_style(...)` رسم می‌کند و یک برگهٔ سبک (stylesheet) `.nss` می‌گوید این‌ها چه هستند. شکل این زبان همان CSS است: گزینشگرها (selector)، آکولادها و آبشاری بر پایهٔ ویژگی‌مندی (specificity).

## یک برگهٔ سبک

```nss
/* Variables first; a theme redefines them. */
$surface: blue;
$accent: light_cyan;

Panel { fg: $accent; bg: $surface }
Panel:focused { bold: true }
Panel::row:selected { fg: black; bg: cyan }
Panel:active::row:selected { bg: light_cyan }
Dialog Button.default { fg: white }
#clock { fg: yellow; bg: black }
MenuBar, KeyBar { fg: black; bg: cyan }
```

اعلان‌ها فیلدهای [`Style`](../../reference/navkit/style.md#style) هستند -- `fg`، `bg`، `bold`، `dim`، `italic`، `underline`، `reverse`، `strike` -- یا ویژگی‌ای که یک ویجت اعلام می‌کند (پایین‌تر). مقدارها لیترال‌اند:

| نوع | نگارش |
|---|---|
| رنگ نام‌دار | `black` ... `light_gray`، `dark_gray` ... `white` (شانزده نام VGA) |
| شمارهٔ پالت | `0` تا `255` |
| رنگ واقعی (true colour) | `#0088ff`، `rgb(0, 136, 255)` |
| رنگ خودِ ترمینال | `default` (روی `fg` و `bg`) |
| پرچم | `true`، `false` |
| متغیر | `$name` |

یک ویژگی ناشناخته، مقداری که خوانده نمی‌شود یا متغیری که تعریف نشده، خطایی است که شمارهٔ سطر را نام می‌برد.

## گزینشگرها

| گزینشگر | چه چیزی را می‌گزیند |
|---|---|
| `Panel` | ویجتی که نام کلاس یا یکی از کلاس‌های پایه‌اش `Panel` است |
| `.default` | ویجتی که آن کلاس را در `classes` دارد |
| `:focused` | ویجتی که صفتِ هم‌نامش درست (true) است (`focused`، `focus_within`، `hovered`، `inert` یا هر صفت واکنشیِ خودتان) |
| `:not(.hidden)` | نقیضِ یک گزینشگر مرکب |
| `#clock` | ویجتی که `name` آن `clock` است |
| `Panel::row` | یک *بخش* که ویجت رسم می‌کند، نه یک ویجت |
| `Dialog Button`، `Dialog > Button` | نواده، فرزند |

ویژگی‌مندی همان CSS است: نام‌ها، سپس کلاس‌ها و حالت‌ها، سپس نوع‌ها. در تساوی، قاعده‌ای که دیرتر بارگذاری شده برنده است. `!important` وجود ندارد.

`#name` با [`Widget.name`](../../reference/navkit/widget.md#widgetname) واکنشی جور می‌شود، نه با `id` نشانه‌گذاری. ویجتی که قاعده‌ای نامش را می‌برد در نشانه‌گذاری‌اش به `name: "clock"` نیاز دارد.

## آبشار

[`style`](../../reference/navkit/widget.md#widgetstyle) یک ویجت مقداری محاسبه‌شده است، به این ترتیب:

1. سبکِ والد (همهٔ فیلدهای `Style` به ارث می‌رسند)،
2. قاعده‌های جورشده،
3. [`inline_style`](../../reference/navkit/widget.md#widgetinline_style) خودِ ویجت.

ویجتی که برگهٔ سبک دربارهٔ آن چیزی نمی‌گوید شبیه نگهدارنده‌اش دیده می‌شود. به `style` نمی‌توان مقدار داد؛ سبکِ یک ویجتِ تنها را از راه سبک درون‌خطی‌اش تغییر دهید، یا با افزودن یک کلاس به آن:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

تنها صفت‌های واکنشی سبک را دوباره اعمال می‌کنند: یک `:state` که صفتی معمولی را می‌خواند یک بار جور می‌شود و دیگر هرگز.

## بخش‌ها

آنچه یک ویجت رسم می‌کند و خودش ویجتی جدا نیست -- سطرهای یک فهرست، عنوان یک قاب -- یک بخش است. ویجت بخش‌هایش را اعلام می‌کند و هنگام رسم، حالت‌های آن‌ها را می‌فرستد.

<!-- test -->
```python
from navkit.application import Application
from navkit.reactive import reactive
from navkit.style import BLUE, CYAN, WHITE, YELLOW
from navkit.stylesheet import parse
from navkit.widget import Widget


class Names(Widget):
    parts = ("row",)
    items: tuple[str, ...] = reactive(())
    cursor: int = reactive(0)

    def render(self, surface):
        surface.fill(0, 0, self.width, self.height, " ", self.style)
        for y, name in enumerate(self.items[: self.height]):
            style = self.part_style("row", selected=y == self.cursor, classes=[name.rsplit(".", 1)[-1]])
            surface.draw_text(0, y, name.ljust(self.width), style, self.width)


sheet = parse("""
Names { fg: white; bg: blue }
Names::row.py { fg: yellow }
Names::row:selected { bg: cyan }
""")
names = Names(width=20, height=5)
Application(names, stylesheet=sheet)  # attaching it to an application gives it the sheet
names.items = ("setup.py", "README.md")

assert names.style.fg == WHITE and names.style.bg == BLUE
assert names.part_style("row", selected=True, classes=["py"]).bg == CYAN
assert names.part_style("row", classes=["py"]).fg == YELLOW
```

- `part_style(part, *, classes=(), **states)` کلاس‌ها و حالت‌های بخش را می‌گیرد؛ تنها حالت‌هایی که مقدارشان درست (truthy) است به حساب می‌آیند.
- یک بخش از سبکِ خودِ ویجت ارث می‌برد؛ حالت یا کلاسِ خودِ ویجت می‌تواند یک بخش را محدودتر کند: `Panel:active::row`، `EditWindow.modified::title`.
- نام بخشی که ویجت آن را در `parts` فهرست نکرده، در نخستین رسم استثنا پرتاب می‌کند.
- یک بخش را یک بار در هر سطر یا فریم حل کنید، نه برای هر خانه.

## ویژگی‌های سبک

تنظیمی که رنگ نیست -- یک حاشیه (border)، مجموعه‌ای از نویسه‌ها -- یک [`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty) است که روی ویجتی که آن را می‌خواند اعلام می‌شود. مقدار پیش‌فرض نوع را تعیین می‌کند؛ `values` یک کلمهٔ کلیدی را به مجموعهٔ معینی از کلمات محدود می‌کند. این‌ها به ارث نمی‌رسند.

<!-- test -->
```python
from navkit.application import Application
from navkit.stylesheet import StyleProperty, parse
from navkit.widget import Widget


class Meter(Widget):
    meter_marks = StyleProperty("blocks", values=("blocks", "hashes"))

    def render(self, surface):
        mark = "#" if self.meter_marks == "hashes" else "█"
        surface.draw_text(0, 0, mark * 5, self.style)


meter = Meter(name="cpu")
Application(meter, stylesheet=parse("#cpu { meter_marks: hashes }"))
assert meter.meter_marks == "hashes"

other = Meter()
other.merge_style("meter_marks: blocks")
assert other.meter_marks == "blocks"
```

خواندن یک ویژگی سبک پاسخِ آبشار را می‌دهد؛ مقدار دادن به آن استثنا پرتاب می‌کند. برگهٔ سبکی که ویژگی‌ای را نام ببرد که هیچ ویجتِ واردشده‌ای اعلامش نکرده رد می‌شود، پس **یک برگهٔ سبک پس از وارد شدن ویجت‌هایی که به آن‌ها سبک می‌دهد تجزیه می‌شود**. `Widget.border` (`single`، `double`، ...) و `Widget.caret` (شکل مکان‌نما) روی همهٔ ویجت‌ها اعلام شده‌اند.

## در نشانه‌گذاری

بلوک `style:` یک مؤلفه سبک درون‌خطیِ آن است، با همان دستور زبانِ مقدارهای برگهٔ سبک، متغیرها هم شامل:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## بارگذاری برگه‌های سبک و پوسته‌ها

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) یک برگهٔ سبک را می‌خواند؛ [`read(*paths)`](../../reference/navkit/stylesheet.md#read) و [`load(pairs)`](../../reference/navkit/stylesheet.md#load) چند برگه را به ترتیب ادغام می‌کنند. ابتدا متغیرهای همهٔ آن‌ها ادغام می‌شوند و برگه‌های بعدی برنده‌اند، پس یک پوسته برگهٔ سبکی از تعریف‌های متغیر است که پس از قاعده‌ها بارگذاری می‌شود.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

یک ویجت می‌تواند برگهٔ سبک خودش را در [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet) بیاورد، که در آن صورت به جای برگهٔ برنامه بر خودش و زیردرختش حاکم است.

قاعده‌های Navigator در `navigator/styles/navigator.nss` (همراه با `attributes.nss`) هستند؛ هر پوسته در `navigator/styles/themes/` متغیرها را تعریف می‌کند. `load_scheme(theme)` در `navigator/lib/appearance/scheme.py` ویجت‌ها را وارد می‌کند و برگه‌ها را به ترتیب می‌خواند:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` یکی را هنگام آغاز برمی‌گزیند و `--list-themes` نام آن‌ها را فهرست می‌کند؛ پالت‌های کاربر در *گزینه‌ها > رنگ‌ها* و پوسته‌های ذخیره‌شده کنار `navigator.ini` نگهداری می‌شوند.
