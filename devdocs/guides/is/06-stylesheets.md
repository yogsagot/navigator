<!-- source: 315cf2589486 -->
# Stílblöð

Litir eru aldrei skrifaðir í kóða. Viðmótshluti teiknar með `self.style` eða `self.part_style(...)`, og stílblað
`.nss` segir hvað þau eru. Málið er CSS að lögun: veljarar, slaufusvigar og keðjuvirkni eftir sértækni.

## Stílblað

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

Yfirlýsingar eru svið [`Style`](../../reference/navkit/style.md#style) -- `fg`, `bg`, `bold`, `dim`, `italic`,
`underline`, `reverse`, `strike` -- eða eiginleiki sem viðmótshluti skilgreinir (sjá neðar). Gildin eru lesgildi
(literals):

| Tegund | Ritháttur |
|---|---|
| nefndur litur | `black` ... `light_gray`, `dark_gray` ... `white` (sextán VGA-nöfnin) |
| vísir í litaspjald | `0` til `255` |
| raunlitur (true colour) | `#0088ff`, `rgb(0, 136, 255)` |
| litur útstöðvarinnar sjálfrar | `default` (í `fg` og `bg`) |
| flagg | `true`, `false` |
| breyta | `$name` |

Óþekktur eiginleiki, ólæsilegt gildi eða óskilgreind breyta er villa sem tilgreinir línuna.

## Veljarar

| Veljari | Á við |
|---|---|
| `Panel` | viðmótshluta sem hefur klasa, eða grunnklasa, sem heitir `Panel` |
| `.default` | viðmótshluta sem hefur þann klasa í `classes` |
| `:focused` | viðmótshluta þar sem samnefnd eigind er sönn (`focused`, `focus_within`, `hovered`, `inert` eða hvaða hvarfgjörn eigind þín sem er) |
| `:not(.hidden)` | neitun samsetts veljara |
| `#clock` | viðmótshluta sem hefur `name` jafnt `clock` |
| `Panel::row` | *hluta* sem viðmótshlutinn teiknar, ekki viðmótshluta |
| `Dialog Button`, `Dialog > Button` | afkomanda, barn |

Sértæknin er sú sama og í CSS: nöfn, síðan klasar og stöður, síðan tegundir. Við jafntefli ræður reglan sem var
hlaðin síðar. Það er ekkert `!important`.

`#name` á við hvarfgjarna [`Widget.name`](../../reference/navkit/widget.md#widgetname), ekki `id` í ívafi.
Viðmótshluti sem regla nefnir þarf `name: "clock"` í ívafi sínu.

## Keðjuvirknin

[`style`](../../reference/navkit/widget.md#widgetstyle) viðmótshluta er reiknað gildi, í þessari röð:

1. stíll foreldrisins (öll svið `Style` erfast),
2. reglurnar sem eiga við,
3. eigin [`inline_style`](../../reference/navkit/widget.md#widgetinline_style) viðmótshlutans.

Viðmótshluti sem stílblaðið segir ekkert um lítur út eins og ílátið hans. Ekki er hægt að gefa `style` gildi;
breyttu stíl eins viðmótshluta með innfelldum stíl hans eða með því að merkja hann með klasa:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

Aðeins hvarfgjarnar eigindir breyta stílnum: `:state` sem les venjulega eigind á við einu sinni og aldrei aftur.

## Hlutar

Það sem viðmótshluti teiknar og er ekki sérstakur viðmótshluti -- línur lista, titill ramma -- er hluti.
Viðmótshlutinn skilgreinir hluta sína og gefur upp stöður þeirra þegar hann teiknar.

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

- `part_style(part, *, classes=(), **states)` tekur við klösum og stöðum hlutans; aðeins sannar stöður gilda.
- Hluti erfir eigin stíl viðmótshlutans; staða eða klasi viðmótshlutans sjálfs getur þrengt hluta:
  `Panel:active::row`, `EditWindow.modified::title`.
- Heiti hluta sem viðmótshlutinn telur ekki upp í `parts` veldur villu við fyrstu teikningu.
- Leystu úr hluta einu sinni í hverri línu eða ramma, ekki í hverjum reit.

## Stíleiginleikar

Stilling sem er ekki litur -- rammi, safn stafa -- er
[`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty) sem er skilgreindur á viðmótshlutanum sem les
hann. Sjálfgefna gildið ákveður tegundina; `values` takmarkar lykilorð við tiltekinn orðaforða. Þessir eiginleikar
erfast ekki.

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

Lestur stíleiginleika gefur svar keðjuvirkninnar; að gefa honum gildi veldur villu. Stílblaði sem nefnir eiginleika
sem enginn innfluttur viðmótshluti skilgreinir er hafnað, svo að **stílblað er þáttað eftir að viðmótshlutarnir sem
það stílar hafa verið fluttir inn**. `Widget.border` (`single`, `double`, ...) og `Widget.caret` (lögun bendilsins)
eru skilgreindir á öllum viðmótshlutum.

## Í ívafi

`style:`-bálkur íhlutar er innfelldur stíll hans, í sömu gildamálfræði og stílblaðið, breytur meðtaldar:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## Að hlaða stílblöðum og þemum

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) les eitt stílblað;
[`read(*paths)`](../../reference/navkit/stylesheet.md#read) og
[`load(pairs)`](../../reference/navkit/stylesheet.md#load) sameina nokkur í röð. Breytum úr þeim öllum er steypt
saman fyrst og þær síðari ráða, svo að þema er stílblað með skilgreiningum breyta sem er hlaðið á eftir reglunum.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

Viðmótshluti getur komið með eigið stílblað í
[`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet), sem ræður þá yfir honum og undirtré hans í stað
stílblaðs forritsins.

Reglur Navigator eru `navigator/styles/navigator.nss` (ásamt `attributes.nss`); hvert þema í
`navigator/styles/themes/` skilgreinir breyturnar. `load_scheme(theme)` í `navigator/lib/appearance/scheme.py` flytur
viðmótshlutana inn og les þau í röð:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` velur eitt við ræsingu og `--list-themes` telur þau upp; litaspjöld notandans úr *Valkostir > Litir*
og vistuð þemu hans eru geymd við hlið `navigator.ini`.
