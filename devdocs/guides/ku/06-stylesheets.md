<!-- source: 315cf2589486 -->
# Pelên şêwazan

Reng qet di kodê de nayên nivîsandin. Widgetek bi `self.style` an `self.part_style(...)` xêz dike, û pelê şêwazan
(stylesheet) `.nss` dibêje ew çi ne. Ziman di şiklê xwe de CSS e: hilbijêr (selector), kevanên qemitî, kaskadeke li
gorî taybetbûnê (specificity).

## Pelek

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

Danezan qadên [`Style`](../../reference/navkit/style.md#style) in -- `fg`, `bg`, `bold`, `dim`, `italic`,
`underline`, `reverse`, `strike` -- an taybetmendiyeke (property) ku widgetek diyar dike (li jêr). Nirx literal in:

| Cure | Nivîsandin |
|---|---|
| rengê bi nav | `black` ... `light_gray`, `dark_gray` ... `white` (şazdeh navên VGA) |
| indeksa paletê | `0` heta `255` |
| rengê rastîn (true colour) | `#0088ff`, `rgb(0, 136, 255)` |
| yê termînalê bi xwe | `default` (li ser `fg` û `bg`) |
| ala | `true`, `false` |
| guhêrbar | `$name` |

Taybetmendiyeke nenas, nirxeke ku nayê xwendin an guhêrbareke nediyarkirî xeletiyek e ku rêzê bi nav dike.

## Hilbijêr

| Hilbijêr | Li çi tê |
|---|---|
| `Panel` | widgeta ku navê class-a wê, an yê class-eke wê ya bingehîn, `Panel` e |
| `.default` | widgeta ku ew class di `classes` a wê de heye |
| `:focused` | widgeta ku atrîbuta wê ya bi wî navî rast e (`focused`, `focus_within`, `hovered`, `inert`, an her atrîbuteke reaktîf a te) |
| `:not(.hidden)` | neyîniya hilbijêreke hevedudanî (compound) |
| `#clock` | widgeta ku `name` a wê `clock` e |
| `Panel::row` | *beşek* ku widget xêz dike, ne widgetek |
| `Dialog Button`, `Dialog > Button` | nevî (descendant), zarok |

Taybetbûn ya CSS-ê ye: nav, paşê class û rewş, paşê cure. Di wekheviyê de qaîdeya ku paşê hatiye barkirin bi ser
dikeve. `!important` tune.

`#name` li [`Widget.name`](../../reference/navkit/widget.md#widgetname) a reaktîf tê, ne li `id` a nîşankirinê.
Widgeta ku qaîdeyek wê bi nav dike di nîşankirina xwe de `name: "clock"` hewce dike.

## Kaskad

[`style`](../../reference/navkit/widget.md#widgetstyle) a widgetekê nirxeke hesabkirî (computed) ye, bi vê rêzê:

1. şêwaza dêûbav (her qada `Style` tê mîraskirin),
2. qaîdeyên ku lê tên,
3. [`inline_style`](../../reference/navkit/widget.md#widgetinline_style) a widgetê bi xwe.

Widgeta ku pelê şêwazan li ser wê tiştekî nabêje wekî konteynera xwe xuya dike. Nirx ji `style` re nayê dayîn; şêwaza
widgetekê tenê bi şêwaza wê ya inline, an bi nîşankirina wê bi class-ekê, biguherîne:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

Tenê atrîbutên reaktîf şêwazê nû dikin: `:state` ku atrîbuteke asayî dixwîne carekê li hev tê û careke din qet na.

## Beş

Tiştê ku widgetek xêz dike û ne widgeteke wê ya xwe ye -- rêzên lîsteyekê, sernavê çarçoveyekê -- beşek e. Widget
beşên xwe diyar dike û gava xêz dike rewşên wan dide.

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

- `part_style(part, *, classes=(), **states)` class û rewşên beşê digire; tenê rewşên rast (truthy) tên hesibandin.
- Beşek ji şêwaza widgetê bi xwe mîras digire; rewş an class-eke widgetê bi xwe dikare beşekê teng bike:
  `Panel:active::row`, `EditWindow.modified::title`.
- Navê beşekê ku widget di `parts` de nanivîse di xêzkirina yekem de îstîsnayekê davêje.
- Beşekê carekê ji bo her rêzê an çarçoveyê çareser bike, ne ji bo her şaneyê.

## Taybetmendiyên şêwazê

Mîhengek ku ne reng e -- sînorek, komek tîpan -- [`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty)
ye ku li ser widgeta ku wê dixwîne tê diyarkirin. Nirxa standard cureyê dide; `values` peyveke sereke (keyword) bi
ferhengokekê sînor dike. Ev nayên mîraskirin.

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

Xwendina taybetmendiyeke şêwazê bersiva kaskadê dide; dayîna nirxekê jê re îstîsnayekê davêje. Pelê şêwazan ê ku
taybetmendiyekê bi nav dike ku tu widgeteke importkirî wê diyar nake tê redkirin, ji ber vê **pelê şêwazan piştî
import kirina widgetên ku ew şêwaz dike tê parse kirin**. `Widget.border` (`single`, `double`, ...) û `Widget.caret`
(şiklê nîşankerê) li ser her widgetê diyarkirî ne.

## Di nîşankirinê de

Bloka `style:` a pêkhateyekê şêwaza wê ya inline e, bi rêzimana nirxan a pelê şêwazan bi xwe, guhêrbar jî tê de:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## Barkirina pelên şêwazan û temayan

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) pelekî dixwîne;
[`read(*paths)`](../../reference/navkit/stylesheet.md#read) û [`load(pairs)`](../../reference/navkit/stylesheet.md#load)
çend pelan bi rêzê dikin yek. Guhêrbarên hemûyan pêşî tên yekkirin, yên paşê bi ser dikevin, ji ber vê tema pelekî
pênaseyên guhêrbaran e ku piştî qaîdeyan tê barkirin.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

Widgetek dikare pelê xwe yê şêwazan di [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet) de bîne, ku
wê demê li şûna yê sepanê wê û binedara (subtree) wê birêve dibe.

Qaîdeyên Navigator `navigator/styles/navigator.nss` in (bi `attributes.nss` re); her temayek di
`navigator/styles/themes/` de guhêrbaran pênase dike. `load_scheme(theme)` di `navigator/lib/appearance/scheme.py`
de widgetan import dike û wan bi rêzê dixwîne:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` di destpêkê de yekê hildibijêre û `--list-themes` navên wan dide; paletên bikarhêner ên
*Vebijark > Reng* û temayên wî yên tomarkirî li kêleka `navigator.ini` dimînin.
