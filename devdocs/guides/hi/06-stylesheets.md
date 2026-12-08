<!-- source: 315cf2589486 -->
# स्टाइलशीट

रंग कभी कोड में नहीं लिखे जाते। विजेट `self.style` या `self.part_style(...)` से पेंट करता है, और `.nss` स्टाइलशीट बताती है कि वे क्या हैं। भाषा का आकार CSS जैसा है: सेलेक्टर, धनुकोष्ठक (braces), स्पेसिफ़िसिटी के अनुसार कैस्केड।

## एक शीट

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

डिक्लेरेशन [`Style`](../../reference/navkit/style.md#style) के फ़ील्ड होते हैं -- `fg`, `bg`, `bold`, `dim`, `italic`, `underline`, `reverse`, `strike` -- या कोई प्रॉपर्टी जिसे विजेट घोषित करता है (नीचे देखें)। मान लिटरल होते हैं:

| प्रकार | लिखने का ढंग |
|---|---|
| नाम वाला रंग | `black` ... `light_gray`, `dark_gray` ... `white` (सोलह VGA नाम) |
| पैलेट इंडेक्स | `0` से `255` तक |
| ट्रू कलर | `#0088ff`, `rgb(0, 136, 255)` |
| टर्मिनल का अपना | `default` (`fg` और `bg` पर) |
| फ़्लैग | `true`, `false` |
| वेरिएबल | `$name` |

अज्ञात प्रॉपर्टी, न पढ़ा जा सकने वाला मान या अपरिभाषित वेरिएबल एक त्रुटि है, जो पंक्ति का नाम बताती है।

## सेलेक्टर

| सेलेक्टर | किससे मेल खाता है |
|---|---|
| `Panel` | वह विजेट जिसकी क्लास, या कोई बेस क्लास, `Panel` नाम की है |
| `.default` | वह विजेट जिसके `classes` में वह क्लास है |
| `:focused` | वह विजेट जिसका उस नाम का ऐट्रिब्यूट सत्य है (`focused`, `focus_within`, `hovered`, `inert`, या आपका कोई भी रिएक्टिव ऐट्रिब्यूट) |
| `:not(.hidden)` | किसी कंपाउंड सेलेक्टर का निषेध |
| `#clock` | वह विजेट जिसका `name` `clock` है |
| `Panel::row` | विजेट द्वारा पेंट किया गया एक *पार्ट*, कोई विजेट नहीं |
| `Dialog Button`, `Dialog > Button` | वंशज (descendant), चाइल्ड |

स्पेसिफ़िसिटी CSS वाली है: पहले नाम, फिर क्लास और स्थितियाँ, फिर टाइप। बराबरी होने पर बाद में लोड हुआ नियम जीतता है। `!important` नहीं है।

`#name` रिएक्टिव [`Widget.name`](../../reference/navkit/widget.md#widgetname) से मेल खाता है, मार्कअप की `id` से नहीं। जिस विजेट का नाम कोई नियम लेता है, उसके मार्कअप में `name: "clock"` चाहिए।

## कैस्केड

विजेट की [`style`](../../reference/navkit/widget.md#widgetstyle) कंप्यूटेड है, इस क्रम में:

1. पैरेंट की स्टाइल (`Style` का हर फ़ील्ड इनहेरिट होता है),
2. मेल खाने वाले नियम,
3. विजेट की अपनी [`inline_style`](../../reference/navkit/widget.md#widgetinline_style)।

जिस विजेट के बारे में शीट कुछ नहीं कहती, वह अपने कंटेनर जैसा दिखता है। `style` असाइन नहीं की जा सकती; किसी एक विजेट की स्टाइल उसकी इनलाइन स्टाइल से बदलिए, या उसे कोई क्लास देकर:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

स्टाइल केवल रिएक्टिव ऐट्रिब्यूट बदलते हैं: साधारण ऐट्रिब्यूट पढ़ने वाला `:state` एक बार मेल खाता है और फिर कभी नहीं।

## पार्ट

विजेट जो कुछ पेंट करता है और जो स्वयं विजेट नहीं है -- सूची की पंक्तियाँ, फ़्रेम का शीर्षक -- वह पार्ट है। विजेट अपने पार्ट घोषित करता है और पेंट करते समय उनकी स्थितियाँ देता है।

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

- `part_style(part, *, classes=(), **states)` पार्ट की क्लास और स्थितियाँ लेता है; केवल सत्य (truthy) स्थितियाँ गिनी जाती हैं।
- पार्ट विजेट की अपनी स्टाइल से इनहेरिट करता है; विजेट की अपनी स्थिति या क्लास किसी पार्ट को सीमित कर सकती है: `Panel:active::row`, `EditWindow.modified::title`।
- जो पार्ट नाम विजेट ने `parts` में नहीं लिखा, वह पहले पेंट पर एक्सेप्शन उठाता है।
- पार्ट को हर पंक्ति या फ़्रेम में एक बार हल कीजिए, हर सेल के लिए नहीं।

## स्टाइल प्रॉपर्टी

जो सेटिंग रंग नहीं है -- कोई बॉर्डर, अक्षरों का कोई समूह -- वह [`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty) है, जो उसी विजेट पर घोषित होती है जो उसे पढ़ता है। डिफ़ॉल्ट मान टाइप तय करता है; `values` किसी कीवर्ड को एक शब्दावली तक सीमित करता है। ये इनहेरिट नहीं होतीं।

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

स्टाइल प्रॉपर्टी पढ़ने पर कैस्केड का उत्तर मिलता है; उसे असाइन करने पर एक्सेप्शन उठता है। जो शीट ऐसी प्रॉपर्टी का नाम लेती है जिसे कोई इम्पोर्ट किया गया विजेट घोषित नहीं करता, उसे अस्वीकार कर दिया जाता है, इसलिए **शीट तब पार्स की जाती है जब वे विजेट इम्पोर्ट हो चुके हों जिन्हें वह स्टाइल करती है**। `Widget.border` (`single`, `double`, ...) और `Widget.caret` (कर्सर का आकार) हर विजेट पर घोषित हैं।

## मार्कअप में

कंपोनेंट का `style:` ब्लॉक उसकी इनलाइन स्टाइल है, शीट के अपने मान-व्याकरण में, वेरिएबल सहित:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## शीट और थीम लोड करना

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) एक शीट पढ़ता है; [`read(*paths)`](../../reference/navkit/stylesheet.md#read) और [`load(pairs)`](../../reference/navkit/stylesheet.md#load) कई शीटों को क्रम से मर्ज करते हैं। सभी के वेरिएबल पहले मर्ज होते हैं, बाद वाले जीतते हैं, इसलिए थीम वेरिएबल परिभाषाओं की एक शीट है जो नियमों के बाद लोड होती है।

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

विजेट [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet) में अपनी शीट ला सकता है, जो फिर ऐप्लिकेशन की शीट के बजाय उस विजेट और उसके सबट्री को नियंत्रित करती है।

Navigator के नियम `navigator/styles/navigator.nss` (साथ में `attributes.nss`) हैं; `navigator/styles/themes/` की हर थीम वेरिएबल परिभाषित करती है। `navigator/lib/appearance/scheme.py` का `load_scheme(theme)` विजेटों को इम्पोर्ट करता है और उन्हें क्रम से पढ़ता है:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` शुरुआत में एक थीम चुनता है और `--list-themes` उनके नाम बताता है; उपयोगकर्ता के *विकल्प > रंग* पैलेट और सहेजी गई थीमें `navigator.ini` के पास रहती हैं।
