<!-- source: 315cf2589486 -->
# स्टाइलसिट

रङहरू कोडमा कहिल्यै लेखिँदैनन्। विजेटले `self.style` वा `self.part_style(...)` ले पेन्ट गर्छ, र ती के हुन् भनेर `.nss` स्टाइलसिटले बताउँछ। भाषाको आकार CSS जस्तै छ: सेलेक्टर, कर्ली ब्रेस, स्पेसिफिसिटी अनुसार क्यास्केड।

## एउटा सिट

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

डिक्लेरेसनहरू [`Style`](../../reference/navkit/style.md#style) का फिल्डहरू हुन् -- `fg`, `bg`, `bold`, `dim`, `italic`, `underline`, `reverse`, `strike` -- वा विजेटले घोषणा गरेको प्रोपर्टी (तल हेर्नुहोस्)। मानहरू लिटरल हुन्:

| प्रकार | लेखाइ |
|---|---|
| नाम भएको रङ | `black` ... `light_gray`, `dark_gray` ... `white` (सोह्र VGA नाम) |
| प्यालेट इन्डेक्स | `0` देखि `255` सम्म |
| ट्रु कलर | `#0088ff`, `rgb(0, 136, 255)` |
| टर्मिनलको आफ्नै | `default` (`fg` र `bg` मा) |
| फ्ल्याग | `true`, `false` |
| भेरिएबल | `$name` |

अज्ञात प्रोपर्टी, पढ्न नसकिने मान वा परिभाषित नगरिएको भेरिएबल लाइन बताउने त्रुटि हो।

## सेलेक्टरहरू

| सेलेक्टर | मेल खान्छ |
|---|---|
| `Panel` | क्लास वा बेस क्लासको नाम `Panel` भएको विजेट |
| `.default` | `classes` मा त्यो क्लास भएको विजेट |
| `:focused` | त्यही नामको एट्रिब्युट सत्य भएको विजेट (`focused`, `focus_within`, `hovered`, `inert`, वा तपाईंको कुनै पनि रियाक्टिभ एट्रिब्युट) |
| `:not(.hidden)` | कम्पाउन्ड सेलेक्टरको उल्टो |
| `#clock` | `name` चाहिँ `clock` भएको विजेट |
| `Panel::row` | विजेटले पेन्ट गर्ने *पार्ट*, विजेट होइन |
| `Dialog Button`, `Dialog > Button` | सन्तान, बच्चा |

स्पेसिफिसिटी CSS कै हो: नाम, त्यसपछि क्लास र अवस्था, अनि प्रकार। बराबरी भएमा पछि लोड गरिएको नियम जित्छ। `!important` छैन।

`#name` ले रियाक्टिभ [`Widget.name`](../../reference/navkit/widget.md#widgetname) सँग मेल खान्छ, मार्कअपको `id` सँग होइन। नियमले नाम लिएको विजेटलाई त्यसको मार्कअपमा `name: "clock"` चाहिन्छ।

## क्यास्केड

विजेटको [`style`](../../reference/navkit/widget.md#widgetstyle) यो क्रममा कम्प्युट हुन्छ:

1. अभिभावकको स्टाइल (हरेक `Style` फिल्ड इनहेरिट हुन्छ),
2. मेल खाने नियमहरू,
3. विजेटको आफ्नै [`inline_style`](../../reference/navkit/widget.md#widgetinline_style)।

सिटले केही नभनेको विजेट आफ्नो कन्टेनर जस्तै देखिन्छ। `style` लाई मान दिन मिल्दैन; एउटै विजेटको स्टाइल त्यसको इनलाइन स्टाइलबाट, वा त्यसलाई क्लासले चिन्ह लगाएर बदल्नुहोस्:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

रियाक्टिभ एट्रिब्युटहरूले मात्र स्टाइल फेरि लागू गराउँछन्: साधारण एट्रिब्युट पढ्ने `:state` एक पटक मेल खान्छ र फेरि कहिल्यै होइन।

## पार्टहरू

विजेटले पेन्ट गर्ने तर आफ्नै विजेट नभएको कुरा -- सूचीका पङ्क्ति, फ्रेमको शीर्षक -- पार्ट हो। विजेटले आफ्ना पार्टहरू घोषणा गर्छ र पेन्ट गर्दा तिनका अवस्थाहरू दिन्छ।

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

- `part_style(part, *, classes=(), **states)` ले पार्टका क्लास र अवस्थाहरू लिन्छ; सत्य (truthy) अवस्थाहरू मात्र गनिन्छन्।
- पार्टले विजेटको आफ्नै स्टाइलबाट इनहेरिट गर्छ; विजेटको आफ्नै अवस्था वा क्लासले पार्टलाई साँघुरो बनाउन सक्छ: `Panel:active::row`, `EditWindow.modified::title`।
- विजेटले `parts` मा सूचीबद्ध नगरेको पार्ट नामले पहिलो पेन्टमा एक्सेप्सन उठाउँछ।
- पार्टलाई हरेक सेलमा होइन, हरेक पङ्क्ति वा फ्रेममा एक पटक रिजल्भ गर्नुहोस्।

## स्टाइल प्रोपर्टीहरू

रङ नभएको सेटिङ -- बोर्डर, अक्षरहरूको सेट -- त्यसलाई पढ्ने विजेटमा घोषणा गरिएको [`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty) हो। पूर्वनिर्धारित मानले प्रकार दिन्छ; `values` ले किवर्डलाई एउटा शब्दभण्डारमा सीमित गर्छ। यिनीहरू इनहेरिट हुँदैनन्।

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

स्टाइल प्रोपर्टी पढ्दा क्यास्केडको उत्तर आउँछ; त्यसलाई मान दिँदा एक्सेप्सन उठ्छ। कुनै पनि इम्पोर्ट गरिएको विजेटले घोषणा नगरेको प्रोपर्टीको नाम लिने सिट अस्वीकार गरिन्छ, त्यसैले **सिट त्यसले स्टाइल गर्ने विजेटहरू इम्पोर्ट भएपछि मात्र पार्स गरिन्छ**। `Widget.border` (`single`, `double`, ...) र `Widget.caret` (कर्सरको आकार) हरेक विजेटमा घोषणा गरिएका छन्।

## मार्कअपमा

कम्पोनेन्टको `style:` ब्लक त्यसको इनलाइन स्टाइल हो, सिटकै मान व्याकरणमा, भेरिएबलहरूसहित:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## सिट र थिम लोड गर्नु

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) ले एउटा सिट पढ्छ; [`read(*paths)`](../../reference/navkit/stylesheet.md#read) र [`load(pairs)`](../../reference/navkit/stylesheet.md#load) ले धेरैलाई क्रमैसँग मर्ज गर्छन्। सबैका भेरिएबलहरू पहिले मर्ज हुन्छन्, पछिल्लाले जित्छन्, त्यसैले थिम भनेको नियमहरूपछि लोड गरिने भेरिएबल परिभाषाहरूको सिट हो।

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

विजेटले [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet) मा आफ्नै सिट ल्याउन सक्छ, जसले त्यसपछि एप्लिकेसनको सट्टा त्यसलाई र त्यसको सबट्रीलाई नियन्त्रण गर्छ।

Navigator का नियमहरू `navigator/styles/navigator.nss` (`attributes.nss` सहित) हुन्; `navigator/styles/themes/` मा रहेको हरेक थिमले भेरिएबलहरू परिभाषित गर्छ। `navigator/lib/appearance/scheme.py` मा रहेको `load_scheme(theme)` ले विजेटहरू इम्पोर्ट गर्छ र तिनलाई क्रमैसँग पढ्छ:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` ले सुरुमा एउटा छान्छ र `--list-themes` ले तिनका नाम बताउँछ; प्रयोगकर्ताका *विकल्पहरू > रङहरू* प्यालेटहरू र सुरक्षित गरिएका थिमहरू `navigator.ini` कै छेउमा रहन्छन्।
