<!-- source: 315cf2589486 -->
# اسٹائل شیٹس

رنگ کبھی کوڈ میں نہیں لکھے جاتے۔ ویجٹ `self.style` یا `self.part_style(...)` سے ڈرا کرتا ہے، اور `.nss` اسٹائل شیٹ بتاتی ہے کہ یہ کیا ہیں۔ یہ زبان شکل میں CSS جیسی ہے: سلیکٹر، قوسین، اور مخصوصیت (specificity) کے لحاظ سے کیسکیڈ۔

## ایک شیٹ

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

ڈیکلریشنز [`Style`](../../reference/navkit/style.md#style) کے فیلڈز ہیں -- `fg`، `bg`، `bold`، `dim`، `italic`، `underline`، `reverse`، `strike` -- یا کوئی پراپرٹی جس کا اعلان ویجٹ خود کرتا ہے (نیچے دیکھیں)۔ قدریں لفظی (literal) ہوتی ہیں:

| قسم | لکھنے کا طریقہ |
|---|---|
| نام والا رنگ | `black` ... `light_gray`، `dark_gray` ... `white` (VGA کے سولہ نام) |
| پیلیٹ انڈیکس | `0` سے `255` تک |
| ٹرو کلر | `#0088ff`، `rgb(0, 136, 255)` |
| ٹرمینل کا اپنا | `default` (`fg` اور `bg` پر) |
| فلیگ | `true`، `false` |
| متغیر | `$name` |

نامعلوم پراپرٹی، ناقابلِ فہم قدر یا غیر متعین متغیر ایک ایرر ہے جو لائن کا نام لیتا ہے۔

## سلیکٹر

| سلیکٹر | کس سے میل کھاتا ہے |
|---|---|
| `Panel` | وہ ویجٹ جس کی کلاس یا کسی بیس کلاس کا نام `Panel` ہو |
| `.default` | وہ ویجٹ جس کے `classes` میں یہ کلاس ہو |
| `:focused` | وہ ویجٹ جس کا اس نام کا ایٹریبیوٹ true ہو (`focused`، `focus_within`، `hovered`، `inert`، یا آپ کا کوئی بھی ری ایکٹو ایٹریبیوٹ) |
| `:not(.hidden)` | کسی مرکب سلیکٹر کی نفی |
| `#clock` | وہ ویجٹ جس کا `name` ہو `clock` |
| `Panel::row` | ایک *حصہ* (part) جسے ویجٹ ڈرا کرتا ہے، خود ویجٹ نہیں |
| `Dialog Button`، `Dialog > Button` | نسل در نسل اولاد (descendant)، براہِ راست چائلڈ |

مخصوصیت CSS والی ہے: پہلے نام، پھر کلاسیں اور حالتیں، پھر ٹائپ۔ برابری کی صورت میں بعد میں لوڈ ہونے والا قاعدہ جیتتا ہے۔ `!important` موجود نہیں۔

`#name` ری ایکٹو [`Widget.name`](../../reference/navkit/widget.md#widgetname) سے میل کھاتا ہے، مارک اپ کی `id` سے نہیں۔ جس ویجٹ کا نام کوئی قاعدہ لیتا ہے اسے اپنے مارک اپ میں `name: "clock"` چاہیے۔

## کیسکیڈ

کسی ویجٹ کا [`style`](../../reference/navkit/widget.md#widgetstyle) کمپیوٹڈ ہے، اس ترتیب سے:

1. پیرنٹ کا اسٹائل (`Style` کا ہر فیلڈ وراثت میں ملتا ہے)،
2. میل کھانے والے قواعد،
3. ویجٹ کا اپنا [`inline_style`](../../reference/navkit/widget.md#widgetinline_style)۔

جس ویجٹ کے بارے میں شیٹ کچھ نہ کہے وہ اپنے کنٹینر جیسا دکھتا ہے۔ `style` کو اسائن نہیں کیا جا سکتا؛ کسی ایک ویجٹ کا اسٹائل اس کے ان لائن اسٹائل کے ذریعے بدلیں، یا اسے کوئی کلاس دے کر:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

صرف ری ایکٹو ایٹریبیوٹس اسٹائل دوبارہ بدلتے ہیں: کسی عام ایٹریبیوٹ کو پڑھنے والی `:state` ایک بار میل کھاتی ہے اور پھر کبھی نہیں۔

## حصے

ویجٹ جو کچھ ڈرا کرتا ہے اور جو خود الگ ویجٹ نہیں -- فہرست کی قطاریں، فریم کا عنوان -- وہ ایک حصہ (part) ہے۔ ویجٹ اپنے حصوں کا اعلان کرتا ہے اور ڈرا کرتے وقت ان کی حالتیں دیتا ہے۔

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

- `part_style(part, *, classes=(), **states)` حصے کی کلاسیں اور حالتیں لیتا ہے؛ صرف truthy حالتیں شمار ہوتی ہیں۔
- حصہ ویجٹ کے اپنے اسٹائل سے وراثت لیتا ہے؛ ویجٹ کی اپنی حالت یا کلاس کسی حصے کو محدود کر سکتی ہے: `Panel:active::row`، `EditWindow.modified::title`۔
- جس حصے کا نام ویجٹ اپنے `parts` میں درج نہ کرے، وہ پہلی بار ڈرا کرتے ہی ایکسیپشن پھینکتا ہے۔
- حصے کا اسٹائل ہر قطار یا فریم میں ایک بار نکالیں، ہر خانے (cell) کے لیے نہیں۔

## اسٹائل پراپرٹیز

جو ترتیب رنگ نہیں -- بارڈر، حروف کا کوئی سیٹ -- وہ ایک [`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty) ہے جس کا اعلان اسی ویجٹ پر ہوتا ہے جو اسے پڑھتا ہے۔ ڈیفالٹ قدر ٹائپ متعین کرتی ہے؛ `values` کلیدی لفظ کو ایک مقررہ ذخیرۂ الفاظ تک محدود کرتا ہے۔ یہ وراثت میں نہیں ملتیں۔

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

اسٹائل پراپرٹی پڑھنے سے کیسکیڈ کا جواب ملتا ہے؛ اسے اسائن کرنا ایکسیپشن پھینکتا ہے۔ جو شیٹ ایسی پراپرٹی کا نام لے جس کا اعلان کسی امپورٹ شدہ ویجٹ نے نہ کیا ہو وہ رد کر دی جاتی ہے، اس لیے **شیٹ ان ویجٹس کے امپورٹ ہونے کے بعد پارس ہوتی ہے جنہیں وہ اسٹائل کرتی ہے**۔ `Widget.border` (`single`، `double`، ...) اور `Widget.caret` (کرسر کی شکل) کا اعلان ہر ویجٹ پر ہوتا ہے۔

## مارک اپ میں

کمپوننٹ کا `style:` بلاک اس کا ان لائن اسٹائل ہے، شیٹ ہی کی قدروں کی گرامر میں، متغیرات سمیت:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## شیٹس اور تھیمز لوڈ کرنا

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) ایک شیٹ پڑھتا ہے؛ [`read(*paths)`](../../reference/navkit/stylesheet.md#read) اور [`load(pairs)`](../../reference/navkit/stylesheet.md#load) کئی شیٹس کو ترتیب سے ضم کرتے ہیں۔ ان سب کے متغیرات پہلے ضم ہوتے ہیں، بعد والے غالب رہتے ہیں، اس لیے تھیم متغیرات کی تعریفوں کی ایک شیٹ ہے جو قواعد کے بعد لوڈ ہوتی ہے۔

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

ویجٹ [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet) میں اپنی شیٹ لا سکتا ہے، جو پھر ایپلیکیشن کی شیٹ کے بجائے اس پر اور اس کے ذیلی درخت پر لاگو ہوتی ہے۔

Navigator کے قواعد `navigator/styles/navigator.nss` میں ہیں (`attributes.nss` کے ساتھ)؛ `navigator/styles/themes/` میں ہر تھیم متغیرات کی تعریف کرتی ہے۔ `navigator/lib/appearance/scheme.py` میں `load_scheme(theme)` ویجٹس امپورٹ کرتا ہے اور شیٹس کو ترتیب سے پڑھتا ہے:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` شروع میں ایک تھیم چنتا ہے اور `--list-themes` ان کے نام بتاتا ہے؛ صارف کے *اختیارات > رنگ* والے پیلیٹ اور محفوظ کی گئی تھیمز `navigator.ini` کے ساتھ رکھی جاتی ہیں۔
