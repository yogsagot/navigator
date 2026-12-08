<!-- source: 315cf2589486 -->
# Mga stylesheet

Hindi kailanman isinusulat sa code ang mga kulay. Nagpi-paint ang isang widget gamit ang `self.style` o
`self.part_style(...)`, at isang `.nss` stylesheet ang nagsasabi kung ano ang mga iyon. Ang wika ay may hugis ng CSS:
mga selector, mga brace, isang cascade ayon sa specificity.

## Isang sheet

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

Ang mga deklarasyon ay ang mga field ng [`Style`](../../reference/navkit/style.md#style) -- `fg`, `bg`, `bold`, `dim`,
`italic`, `underline`, `reverse`, `strike` -- o isang property na idinedeklara ng isang widget (tingnan sa ibaba).
Mga literal ang mga value:

| Uri | Pagsulat |
|---|---|
| kulay na may pangalan | `black` ... `light_gray`, `dark_gray` ... `white` (ang labing-anim na pangalan ng VGA) |
| index sa palette | `0` hanggang `255` |
| true colour | `#0088ff`, `rgb(0, 136, 255)` |
| sariling kulay ng terminal | `default` (sa `fg` at `bg`) |
| flag | `true`, `false` |
| variable | `$name` |

Ang hindi kilalang property, ang value na hindi mabasa o ang variable na hindi nakadeklara ay isang error na
nagsasabi ng linya.

## Mga selector

| Selector | Tumutugma sa |
|---|---|
| `Panel` | widget na ang class, o isang base class nito, ay may pangalang `Panel` |
| `.default` | widget na may ganoong class sa `classes` |
| `:focused` | widget na ang attribute na may ganoong pangalan ay true (`focused`, `focus_within`, `hovered`, `inert`, o anumang reactive attribute mo) |
| `:not(.hidden)` | ang negasyon ng isang compound |
| `#clock` | widget na ang `name` ay `clock` |
| `Panel::row` | isang *part* na pinipinta ng widget, hindi isang widget |
| `Dialog Button`, `Dialog > Button` | descendant, child |

Ang specificity ay gaya ng sa CSS: mga pangalan, pagkatapos ang mga class at state, pagkatapos ang mga type. Kapag
patas, nananalo ang rule na na-load sa huli. Walang `!important`.

Tumutugma ang `#name` sa reactive na [`Widget.name`](../../reference/navkit/widget.md#widgetname), hindi sa `id` ng
markup. Ang widget na pinangangalanan ng isang rule ay nangangailangan ng `name: "clock"` sa markup nito.

## Ang cascade

Computed ang [`style`](../../reference/navkit/widget.md#widgetstyle) ng isang widget, sa ganitong ayos:

1. ang style ng parent (minamana ang bawat field ng `Style`),
2. ang mga rule na tumutugma,
3. ang sariling [`inline_style`](../../reference/navkit/widget.md#widgetinline_style) ng widget.

Ang widget na walang sinasabi ang sheet tungkol dito ay kamukha ng container nito. Hindi maaaring i-assign ang
`style`; baguhin ang style ng iisang widget sa pamamagitan ng inline style nito, o sa pagbibigay dito ng isang class:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

Tanging ang mga reactive attribute ang nagre-restyle: ang `:state` na bumabasa ng plain attribute ay tumutugma nang
isang beses at hindi na muli.

## Mga part

Ang pinipinta ng isang widget na hindi sariling widget -- ang mga row ng isang listahan, ang pamagat ng isang frame --
ay isang part. Idinedeklara ng widget ang mga part nito at ipinapasa ang kanilang mga state kapag nagpi-paint ito.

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

- Tinatanggap ng `part_style(part, *, classes=(), **states)` ang mga class at state ng part; ang mga truthy na state
  lamang ang binibilang.
- Nagmamana ang isang part mula sa sariling style ng widget; maaaring paliitin ng sariling state o class ng widget ang
  isang part: `Panel:active::row`, `EditWindow.modified::title`.
- Ang pangalan ng part na hindi nakalista ng widget sa `parts` ay nagre-raise ng exception sa unang paint.
- Kunin ang style ng isang part nang isang beses bawat row o frame, hindi bawat cell.

## Mga style property

Ang setting na hindi kulay -- isang border, isang hanay ng mga character -- ay isang
[`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty) na idinedeklara sa widget na bumabasa nito. Ang
default ang nagbibigay ng type; nililimitahan ng `values` ang isang keyword sa isang bokabularyo. Hindi namamana ang
mga ito.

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

Ang pagbasa ng isang style property ay nagbibigay ng sagot ng cascade; ang pag-assign dito ay nagre-raise ng
exception. Tinatanggihan ang sheet na nagbabanggit ng property na walang na-import na widget na nagdedeklara, kaya
**pina-parse ang isang sheet pagkatapos ma-import ang mga widget na sine-style nito**.
Idinedeklara sa bawat widget ang `Widget.border` (`single`, `double`, ...) at ang `Widget.caret` (ang hugis ng
cursor).

## Sa markup

Ang `style:` block ng isang component ay ang inline style nito, sa sariling grammar ng value ng sheet, kasama ang mga
variable:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## Pag-load ng mga sheet at theme

Nagbabasa ang [`parse(text)`](../../reference/navkit/stylesheet.md#parse) ng isang sheet;
pinagsasama ng [`read(*paths)`](../../reference/navkit/stylesheet.md#read) at ng
[`load(pairs)`](../../reference/navkit/stylesheet.md#load) ang ilan, nang sunud-sunod. Pinagsasama muna ang mga
variable mula sa lahat ng mga ito, at nananalo ang mga huli, kaya ang isang theme ay isang sheet ng mga depinisyon ng
variable na na-load pagkatapos ng mga rule.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

Maaaring magdala ang isang widget ng sarili nitong sheet sa
[`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet), na siyang namamahala rito at sa subtree nito sa
halip na ang sa application.

Nasa `navigator/styles/navigator.nss` (kasama ang `attributes.nss`) ang mga rule ng Navigator; idinedeklara ng bawat
theme sa `navigator/styles/themes/` ang mga variable. Ini-import ng `load_scheme(theme)` sa
`navigator/lib/appearance/scheme.py` ang mga widget at binabasa ang mga ito nang sunud-sunod:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

Pumipili ng isa ang `--theme NAME` sa pagsisimula at pinangangalanan sila ng `--list-themes`; ang mga palette ng user
mula sa *Mga opsyon > Mga Kulay* at ang mga naka-store na theme ay nasa tabi ng `navigator.ini`.
