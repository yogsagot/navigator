<!-- source: 315cf2589486 -->
# სტილების ცხრილები

ფერები კოდში არასოდეს იწერება. ვიჯეტი ხატავს `self.style`-ით ან `self.part_style(...)`-ით, ხოლო სტილების ცხრილი
`.nss` ამბობს, რა არის ისინი. ენა ფორმით CSS-ია: სელექტორები, ფიგურული ფრჩხილები, კასკადი სპეციფიკურობის მიხედვით.

## ცხრილი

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

დეკლარაციები არის [`Style`](../../reference/navkit/style.md#style)-ის ველები -- `fg`, `bg`, `bold`, `dim`, `italic`,
`underline`, `reverse`, `strike` -- ან თვისება, რომელსაც ვიჯეტი აცხადებს (იხ. ქვემოთ). მნიშვნელობები ლიტერალებია:

| სახე | ჩაწერა |
|---|---|
| დასახელებული ფერი | `black` ... `light_gray`, `dark_gray` ... `white` (VGA-ს თექვსმეტი სახელი) |
| პალიტრის ინდექსი | `0`-დან `255`-მდე |
| სრული ფერი (true colour) | `#0088ff`, `rgb(0, 136, 255)` |
| ტერმინალის საკუთარი | `default` (`fg`-სა და `bg`-ზე) |
| ალამი | `true`, `false` |
| ცვლადი | `$name` |

უცნობი თვისება, წაუკითხავი მნიშვნელობა ან განუსაზღვრელი ცვლადი შეცდომაა, რომელიც სტრიქონს ასახელებს.

## სელექტორები

| სელექტორი | ემთხვევა |
|---|---|
| `Panel` | ვიჯეტს, რომლის კლასს ან საბაზო კლასს ჰქვია `Panel` |
| `.default` | ვიჯეტს, რომლის `classes`-შიც ეს კლასია |
| `:focused` | ვიჯეტს, რომლის ამავე სახელის ატრიბუტი ჭეშმარიტია (`focused`, `focus_within`, `hovered`, `inert` ან თქვენი ნებისმიერი რეაქტიული ატრიბუტი) |
| `:not(.hidden)` | შედგენილი სელექტორის უარყოფას |
| `#clock` | ვიჯეტს, რომლის `name` არის `clock` |
| `Panel::row` | *ნაწილს*, რომელსაც ვიჯეტი ხატავს, და არა ვიჯეტს |
| `Dialog Button`, `Dialog > Button` | შთამომავალს, შვილს |

სპეციფიკურობა CSS-ისაა: ჯერ სახელები, შემდეგ კლასები და მდგომარეობები, შემდეგ ტიპები. თანაბრობისას იმარჯვებს
მოგვიანებით ჩატვირთული წესი. `!important` არ არსებობს.

`#name` ემთხვევა რეაქტიულ [`Widget.name`](../../reference/navkit/widget.md#widgetname)-ს და არა მარკირების `id`-ს.
ვიჯეტს, რომელსაც წესი ასახელებს, მარკირებაში სჭირდება `name: "clock"`.

## კასკადი

ვიჯეტის [`style`](../../reference/navkit/widget.md#widgetstyle) გამოთვლადია, ამ თანმიმდევრობით:

1. მშობლის სტილი (`Style`-ის ყოველი ველი მემკვიდრეობით გადადის),
2. შესაბამისი წესები,
3. ვიჯეტის საკუთარი [`inline_style`](../../reference/navkit/widget.md#widgetinline_style).

ვიჯეტი, რომლის შესახებაც ცხრილი არაფერს ამბობს, თავის კონტეინერს ჰგავს. `style`-ის მინიჭება შეუძლებელია; ცალკეული
ვიჯეტის სტილი შეცვალეთ მისი ჩაშენებული (inline) სტილით ან მისთვის კლასის მინიჭებით:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

სტილს მხოლოდ რეაქტიული ატრიბუტები ცვლის: `:state`, რომელიც ჩვეულებრივ ატრიბუტს კითხულობს, ერთხელ დაემთხვევა და
აღარასოდეს.

## ნაწილები

რასაც ვიჯეტი ხატავს და რაც თავად ვიჯეტი არ არის -- სიის სტრიქონები, ჩარჩოს სათაური -- ნაწილია. ვიჯეტი თავის
ნაწილებს აცხადებს და დახატვისას მათ მდგომარეობებს გადასცემს.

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

- `part_style(part, *, classes=(), **states)` იღებს ნაწილის კლასებსა და მდგომარეობებს; მხოლოდ ჭეშმარიტი
  მდგომარეობები ითვლება.
- ნაწილი ვიჯეტის საკუთარი სტილისგან მემკვიდრეობს; ვიჯეტის საკუთარ მდგომარეობას ან კლასს შეუძლია ნაწილის დავიწროება:
  `Panel:active::row`, `EditWindow.modified::title`.
- ნაწილის სახელი, რომელიც ვიჯეტს `parts`-ში არ აქვს ჩამოთვლილი, პირველივე დახატვისას გამონაკლისს აგდებს.
- ნაწილი ერთხელ განსაზღვრეთ სტრიქონზე ან კადრზე და არა ყოველ უჯრაზე.

## სტილის თვისებები

პარამეტრი, რომელიც ფერი არ არის -- ჩარჩო, სიმბოლოების ნაკრები -- არის
[`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty), რომელიც გამოცხადებულია მის წამკითხველ ვიჯეტზე.
ნაგულისხმევი მნიშვნელობა ტიპს განსაზღვრავს; `values` საკვანძო სიტყვას ლექსიკონით ზღუდავს. ეს თვისებები
მემკვიდრეობით არ გადადის.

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

სტილის თვისების წაკითხვა კასკადის პასუხს იძლევა; მისი მინიჭება გამონაკლისს აგდებს. ცხრილი, რომელიც ასახელებს
თვისებას, რომელსაც არცერთი იმპორტირებული ვიჯეტი არ აცხადებს, უარყოფილია, ამიტომ **ცხრილი იმ ვიჯეტების
იმპორტის შემდეგ ანალიზდება, რომლებსაც ის სტილს აძლევს**. `Widget.border` (`single`, `double`, ...) და
`Widget.caret` (კურსორის ფორმა) ყოველ ვიჯეტზეა გამოცხადებული.

## მარკირებაში

კომპონენტის ბლოკი `style:` მისი ჩაშენებული სტილია, ცხრილის საკუთარი მნიშვნელობების გრამატიკით, ცვლადების
ჩათვლით:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## ცხრილებისა და თემების ჩატვირთვა

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) ერთ ცხრილს კითხულობს;
[`read(*paths)`](../../reference/navkit/stylesheet.md#read) და [`load(pairs)`](../../reference/navkit/stylesheet.md#load)
რამდენიმეს რიგრიგობით აერთიანებს. ჯერ ყველა მათგანის ცვლადები ერთიანდება, მოგვიანებითები იმარჯვებს, ამიტომ თემა
არის ცვლადების განსაზღვრებების ცხრილი, რომელიც წესების შემდეგ იტვირთება.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

ვიჯეტს შეუძლია საკუთარი ცხრილი მოიტანოს [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet)-ში, რომელიც
მაშინ მას და მის ქვეხეს მართავს აპლიკაციის ცხრილის ნაცვლად.

Navigator-ის წესებია `navigator/styles/navigator.nss` (`attributes.nss`-თან ერთად); ყოველი თემა
`navigator/styles/themes/`-ში ცვლადებს განსაზღვრავს. `load_scheme(theme)` ფაილში
`navigator/lib/appearance/scheme.py` ვიჯეტების იმპორტს აკეთებს და ცხრილებს რიგრიგობით კითხულობს:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` ერთ-ერთს გაშვებისას ირჩევს, `--list-themes` კი მათ ჩამოთვლის; მომხმარებლის პალიტრები (მენიუ *ოფციები > ფერები*)
და შენახული თემები `navigator.ini`-ის გვერდით ინახება.
