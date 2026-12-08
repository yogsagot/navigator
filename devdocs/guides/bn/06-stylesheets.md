<!-- source: 315cf2589486 -->
# স্টাইলশিট

রং কখনো কোডে লেখা হয় না। একটি উইজেট `self.style` বা `self.part_style(...)` দিয়ে আঁকে, আর একটি `.nss` স্টাইলশিট বলে দেয় সেগুলো কী। ভাষাটির গড়ন CSS-এর মতো: সিলেক্টর, বন্ধনী, স্পেসিফিসিটি অনুযায়ী ক্যাসকেড।

## একটি শিট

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

ডিক্লারেশন হলো [`Style`](../../reference/navkit/style.md#style)-এর ফিল্ডগুলো -- `fg`, `bg`, `bold`, `dim`, `italic`, `underline`, `reverse`, `strike` -- অথবা কোনো উইজেটের ঘোষণা করা একটি প্রপার্টি (নিচে দেখুন)। মানগুলো লিটারাল:

| ধরন | লেখার রূপ |
|---|---|
| নামযুক্ত রং | `black` ... `light_gray`, `dark_gray` ... `white` (ষোলোটি VGA নাম) |
| প্যালেট সূচক | `0` থেকে `255` |
| ট্রু কালার | `#0088ff`, `rgb(0, 136, 255)` |
| টার্মিনালের নিজের রং | `default` (`fg` ও `bg`-তে) |
| ফ্ল্যাগ | `true`, `false` |
| ভেরিয়েবল | `$name` |

অজানা প্রপার্টি, পড়া যায় না এমন মান বা সংজ্ঞায়িত নয় এমন ভেরিয়েবল একটি এরর, যা লাইনটির উল্লেখ করে।

## সিলেক্টর

| সিলেক্টর | যার সঙ্গে মেলে |
|---|---|
| `Panel` | যে উইজেটের ক্লাস বা কোনো বেস ক্লাসের নাম `Panel` |
| `.default` | যে উইজেটের `classes`-এ সেই ক্লাস আছে |
| `:focused` | যে উইজেটের ওই নামের অ্যাট্রিবিউট সত্য (`focused`, `focus_within`, `hovered`, `inert`, অথবা আপনার যেকোনো রিঅ্যাক্টিভ অ্যাট্রিবিউট) |
| `:not(.hidden)` | একটি কম্পাউন্ডের নেতিবাচক রূপ |
| `#clock` | যে উইজেটের `name` হলো `clock` |
| `Panel::row` | উইজেটের আঁকা একটি *অংশ* (part), কোনো উইজেট নয় |
| `Dialog Button`, `Dialog > Button` | বংশধর, সরাসরি চাইল্ড |

স্পেসিফিসিটি CSS-এর মতোই: প্রথমে নাম, তারপর ক্লাস ও অবস্থা, তারপর টাইপ। সমান হলে পরে লোড হওয়া নিয়ম জেতে। `!important` নেই।

`#name` রিঅ্যাক্টিভ [`Widget.name`](../../reference/navkit/widget.md#widgetname)-এর সঙ্গে মেলে, মার্কআপের `id`-এর সঙ্গে নয়। কোনো নিয়ম যে উইজেটের নাম নেয়, তার মার্কআপে `name: "clock"` থাকা দরকার।

## ক্যাসকেড

একটি উইজেটের [`style`](../../reference/navkit/widget.md#widgetstyle) একটি গণিত মান (computed), যা এই ক্রমে তৈরি হয়:

1. প্যারেন্টের স্টাইল (প্রতিটি `Style` ফিল্ড উত্তরাধিকারে আসে),
2. মিলে যাওয়া নিয়মগুলো,
3. উইজেটের নিজের [`inline_style`](../../reference/navkit/widget.md#widgetinline_style)।

যে উইজেট সম্পর্কে শিট কিছু বলে না, সেটি তার কন্টেইনারের মতো দেখায়। `style`-এ মান অ্যাসাইন করা যায় না; একটি উইজেটের স্টাইল বদলাতে তার ইনলাইন স্টাইল ব্যবহার করুন, অথবা তাকে একটি ক্লাস দিন:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

শুধু রিঅ্যাক্টিভ অ্যাট্রিবিউটই স্টাইল বদলায়: সাধারণ অ্যাট্রিবিউট পড়া একটি `:state` একবার মেলে, আর কখনো নয়।

## অংশ

একটি উইজেট যা আঁকে কিন্তু যা নিজে আলাদা উইজেট নয় -- তালিকার সারি, ফ্রেমের শিরোনাম -- তা একটি অংশ। উইজেট তার অংশগুলো ঘোষণা করে এবং আঁকার সময় তাদের অবস্থা দিয়ে দেয়।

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

- `part_style(part, *, classes=(), **states)` অংশের ক্লাস ও অবস্থা নেয়; শুধু সত্য অবস্থাগুলো গণ্য হয়।
- একটি অংশ উইজেটের নিজের স্টাইল থেকে উত্তরাধিকার পায়; উইজেটের নিজের অবস্থা বা ক্লাস একটি অংশকে সংকীর্ণ করতে পারে: `Panel:active::row`, `EditWindow.modified::title`।
- উইজেট `parts`-এ যে অংশের নাম রাখে না, সেই নাম প্রথমবার আঁকার সময় এরর তোলে।
- একটি অংশ প্রতি সারি বা প্রতি ফ্রেমে একবার রিজলভ করুন, প্রতি সেলে নয়।

## স্টাইল প্রপার্টি

যে সেটিং রং নয় -- একটি বর্ডার, একগুচ্ছ অক্ষর -- তা একটি [`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty), যা সেটি পড়ে এমন উইজেটে ঘোষণা করা হয়। ডিফল্ট মান টাইপ ঠিক করে; `values` একটি কীওয়ার্ডকে নির্দিষ্ট শব্দভান্ডারে সীমাবদ্ধ রাখে। এগুলো উত্তরাধিকারে আসে না।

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

একটি স্টাইল প্রপার্টি পড়লে ক্যাসকেডের উত্তর পাওয়া যায়; এতে মান অ্যাসাইন করলে এরর ওঠে। যে শিট এমন প্রপার্টির নাম নেয় যা কোনো ইমপোর্ট করা উইজেট ঘোষণা করে না, তা বাতিল হয়, তাই **একটি শিট পার্স করা হয় সেটি যে উইজেটগুলোকে স্টাইল দেয় সেগুলো ইমপোর্ট হওয়ার পরে**। `Widget.border` (`single`, `double`, ...) ও `Widget.caret` (কার্সরের আকার) প্রতিটি উইজেটে ঘোষণা করা আছে।

## মার্কআপে

একটি কম্পোনেন্টের `style:` ব্লক হলো তার ইনলাইন স্টাইল, শিটের নিজের মান-ব্যাকরণে লেখা, ভেরিয়েবলসহ:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## শিট ও থিম লোড করা

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) একটি শিট পড়ে; [`read(*paths)`](../../reference/navkit/stylesheet.md#read) ও [`load(pairs)`](../../reference/navkit/stylesheet.md#load) কয়েকটি শিট ক্রমানুসারে মেশায়। সবগুলোর ভেরিয়েবল আগে মেশানো হয়, পরেরগুলো জেতে, তাই একটি থিম হলো নিয়মগুলোর পরে লোড হওয়া ভেরিয়েবল সংজ্ঞার একটি শিট।

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

একটি উইজেট [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet)-এ নিজের শিট আনতে পারে, যা তখন অ্যাপ্লিকেশনের শিটের বদলে সেটি ও তার সাবট্রিকে নিয়ন্ত্রণ করে।

Navigator-এর নিয়মগুলো আছে `navigator/styles/navigator.nss`-এ (`attributes.nss`-সহ); `navigator/styles/themes/`-এর প্রতিটি থিম ভেরিয়েবলগুলো সংজ্ঞায়িত করে। `navigator/lib/appearance/scheme.py`-এর `load_scheme(theme)` উইজেটগুলো ইমপোর্ট করে এবং শিটগুলো ক্রমানুসারে পড়ে:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` শুরুতে একটি থিম বেছে নেয় এবং `--list-themes` সেগুলোর নাম দেখায়; ব্যবহারকারীর *বিকল্প > রং*-এর প্যালেট ও সংরক্ষিত থিম `navigator.ini`-এর পাশে থাকে।
