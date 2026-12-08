<!-- source: 315cf2589486 -->
# Fletët e stilit

Ngjyrat nuk shkruhen kurrë në kod. Një widget vizatohet me `self.style` ose `self.part_style(...)`, dhe një fletë
stili `.nss` thotë se çfarë janë ato. Gjuha ka formën e CSS-së: përzgjedhës, kllapa gjarpërushe, një kaskadë sipas
specifikës.

## Një fletë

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

Deklarimet janë fushat e [`Style`](../../reference/navkit/style.md#style) -- `fg`, `bg`, `bold`, `dim`, `italic`,
`underline`, `reverse`, `strike` -- ose një veti që deklaron një widget (më poshtë). Vlerat janë literale:

| Lloji | Shkrimi |
|---|---|
| ngjyrë me emër | `black` ... `light_gray`, `dark_gray` ... `white` (gjashtëmbëdhjetë emrat e VGA-së) |
| indeks i paletës | nga `0` deri në `255` |
| ngjyrë e plotë (true colour) | `#0088ff`, `rgb(0, 136, 255)` |
| ajo e vetë terminalit | `default` (te `fg` dhe `bg`) |
| flamur | `true`, `false` |
| ndryshore | `$name` |

Një veti e panjohur, një vlerë që nuk lexohet ose një ndryshore e papërcaktuar është gabim që emërton rreshtin.

## Përzgjedhësit

| Përzgjedhësi | Përputhet me |
|---|---|
| `Panel` | një widget, klasa e të cilit, ose një klasë bazë, quhet `Panel` |
| `.default` | një widget që e ka atë klasë te `classes` |
| `:focused` | një widget, atributi i të cilit me atë emër është i vërtetë (`focused`, `focus_within`, `hovered`, `inert`, ose çdo atribut reaktiv i juaji) |
| `:not(.hidden)` | mohimi i një përzgjedhësi të përbërë |
| `#clock` | një widget, `name` i të cilit është `clock` |
| `Panel::row` | një *pjesë* që vizaton widget-i, jo një widget |
| `Dialog Button`, `Dialog > Button` | pasardhës, fëmijë |

Specifika është ajo e CSS-së: emrat, pastaj klasat dhe gjendjet, pastaj llojet. Në barazim fiton rregulli i ngarkuar
më vonë. Nuk ka `!important`.

`#name` përputhet me [`Widget.name`](../../reference/navkit/widget.md#widgetname) reaktiv, jo me një `id` të shënjimit.
Një widget që e emërton një rregull ka nevojë për `name: "clock"` në shënjimin e tij.

## Kaskada

[`style`](../../reference/navkit/widget.md#widgetstyle) i një widget-i është vlerë e llogaritur, në këtë rend:

1. stili i prindit (çdo fushë e `Style` trashëgohet),
2. rregullat që përputhen,
3. vetë [`inline_style`](../../reference/navkit/widget.md#widgetinline_style) i widget-it.

Një widget për të cilin fleta nuk thotë asgjë duket si kontejneri i tij. `style` nuk mund të caktohet; një widget i
vetëm ristilohet përmes stilit të tij inline, ose duke i vënë një klasë:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

Ristilojnë vetëm atributet reaktive: një `:state` që lexon një atribut të thjeshtë përputhet një herë dhe kurrë më.

## Pjesët

Ajo që vizaton një widget dhe nuk është widget më vete -- rreshtat e një liste, titulli i një kornize -- është një
pjesë. Widget-i i deklaron pjesët e tij dhe ua jep gjendjet kur vizaton.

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

- `part_style(part, *, classes=(), **states)` merr klasat dhe gjendjet e pjesës; llogariten vetëm gjendjet e vërteta.
- Një pjesë trashëgon nga stili i vetë widget-it; një gjendje ose klasë e vetë widget-it mund ta ngushtojë një pjesë:
  `Panel:active::row`, `EditWindow.modified::title`.
- Një emër pjese që widget-i nuk e ka te `parts` ngre një përjashtim në vizatimin e parë.
- Zgjidheni një pjesë një herë për rresht ose kuadër, jo për çdo qelizë.

## Vetitë e stilit

Një cilësim që nuk është ngjyrë -- një kornizë, një grup karakteresh -- është një
[`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty) i deklaruar te widget-i që e lexon. Vlera e
paracaktuar jep llojin; `values` e kufizon një fjalë kyçe në një fjalor. Këto nuk trashëgohen.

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

Leximi i një vetie stili jep përgjigjen e kaskadës; caktimi i saj ngre një përjashtim. Një fletë që emërton një veti
që nuk e deklaron asnjë widget i importuar refuzohet, prandaj **një fletë analizohet pasi të jenë importuar
widget-et që ajo stilon**. `Widget.border` (`single`, `double`, ...) dhe `Widget.caret` (forma e kursorit) janë të
deklaruara te çdo widget.

## Në shënjim

Blloku `style:` i një komponenti është stili i tij inline, në gramatikën e vlerave të vetë fletës, ndryshoret
përfshirë:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## Ngarkimi i fletëve dhe i temave

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) lexon një fletë;
[`read(*paths)`](../../reference/navkit/stylesheet.md#read) dhe
[`load(pairs)`](../../reference/navkit/stylesheet.md#load) bashkojnë disa sipas radhës. Ndryshoret e të gjithave
bashkohen të parat dhe fitojnë ato më të vonat, kështu që një temë është një fletë me përcaktime ndryshoresh e
ngarkuar pas rregullave.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

Një widget mund të sjellë fletën e vet te [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet), e cila
atëherë drejton atë dhe nënpemën e tij në vend të fletës së aplikacionit.

Rregullat e Navigator janë `navigator/styles/navigator.nss` (me `attributes.nss`); çdo temë te
`navigator/styles/themes/` përcakton ndryshoret. `load_scheme(theme)` te `navigator/lib/appearance/scheme.py`
importon widget-et dhe i lexon sipas radhës:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` zgjedh një temë në nisje dhe `--list-themes` i emërton; paletat e përdoruesit nga *Opsione > Ngjyrat*
dhe temat e ruajtura ndodhen pranë `navigator.ini`.
