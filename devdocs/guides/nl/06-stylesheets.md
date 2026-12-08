<!-- source: 315cf2589486 -->
# Stylesheets

Kleuren worden nooit in code geschreven. Een widget tekent met `self.style` of `self.part_style(...)`, en een
`.nss`-stylesheet zegt wat die zijn. De taal heeft de vorm van CSS: selectors, accolades, een cascade op
specificiteit.

## Een stylesheet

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

Declaraties zijn de velden van [`Style`](../../reference/navkit/style.md#style) -- `fg`, `bg`, `bold`, `dim`,
`italic`, `underline`, `reverse`, `strike` -- of een eigenschap die een widget declareert (zie verderop). Waarden zijn
literals:

| Soort | Schrijfwijze |
|---|---|
| benoemde kleur | `black` ... `light_gray`, `dark_gray` ... `white` (de zestien VGA-namen) |
| paletindex | `0` tot `255` |
| true colour | `#0088ff`, `rgb(0, 136, 255)` |
| die van de terminal zelf | `default` (bij `fg` en `bg`) |
| vlag | `true`, `false` |
| variabele | `$name` |

Een onbekende eigenschap, een onleesbare waarde of een niet-gedefinieerde variabele is een fout die de regel noemt.

## Selectors

| Selector | Komt overeen met |
|---|---|
| `Panel` | een widget waarvan de klasse, of een basisklasse, `Panel` heet |
| `.default` | een widget met die klasse in `classes` |
| `:focused` | een widget waarvan het attribuut met die naam waar is (`focused`, `focus_within`, `hovered`, `inert`, of een reactief attribuut van uzelf) |
| `:not(.hidden)` | de ontkenning van een samengestelde selector |
| `#clock` | een widget waarvan de `name` `clock` is |
| `Panel::row` | een *deel* dat de widget tekent, geen widget |
| `Dialog Button`, `Dialog > Button` | afstammeling, kind |

De specificiteit is die van CSS: namen, dan klassen en toestanden, dan typen. Bij gelijkspel wint de regel die later
is geladen. Er is geen `!important`.

`#name` komt overeen met de reactieve [`Widget.name`](../../reference/navkit/widget.md#widgetname), niet met een `id`
uit de opmaak. Een widget die een regel noemt, heeft `name: "clock"` in zijn opmaak nodig.

## De cascade

De [`style`](../../reference/navkit/widget.md#widgetstyle) van een widget wordt berekend, in deze volgorde:

1. de stijl van de ouder (elk veld van `Style` wordt geërfd),
2. de regels die overeenkomen,
3. de eigen [`inline_style`](../../reference/navkit/widget.md#widgetinline_style) van de widget.

Een widget waarover de stylesheet niets zegt, ziet eruit als zijn container. Aan `style` kan niet worden toegewezen;
geef een enkele widget een andere stijl via zijn inline-stijl, of door hem een klasse te geven:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

Alleen reactieve attributen leiden tot een nieuwe stijl: een `:state` die een gewoon attribuut leest, komt één keer
overeen en daarna nooit meer.

## Delen

Wat een widget tekent dat geen eigen widget is -- de regels van een lijst, de titel van een kader -- is een deel. De
widget declareert zijn delen en geeft hun toestanden door wanneer hij tekent.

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

- `part_style(part, *, classes=(), **states)` neemt de klassen en toestanden van het deel; alleen toestanden die waar
  zijn tellen mee.
- Een deel erft van de eigen stijl van de widget; een eigen toestand of klasse van de widget kan een deel nader
  bepalen: `Panel:active::row`, `EditWindow.modified::title`.
- Een deelnaam die de widget niet in `parts` vermeldt, werpt bij de eerste keer tekenen een exceptie op.
- Bepaal de stijl van een deel één keer per regel of frame, niet per cel.

## Stijleigenschappen

Een instelling die geen kleur is -- een rand, een set tekens -- is een
[`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty) die wordt gedeclareerd op de widget die haar
leest. De standaardwaarde bepaalt het type; `values` beperkt een sleutelwoord tot een vocabulaire. Deze worden niet
geërfd.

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

Een stijleigenschap lezen geeft het antwoord van de cascade; er een toewijzen werpt een exceptie op. Een stylesheet
die een eigenschap noemt die geen enkele geïmporteerde widget declareert, wordt geweigerd, dus **een stylesheet wordt
geparsed nadat de widgets die hij opmaakt zijn geïmporteerd**. `Widget.border` (`single`, `double`, ...) en
`Widget.caret` (de vorm van de cursor) zijn op elke widget gedeclareerd.

## In opmaak

Het `style:`-blok van een component is zijn inline-stijl, in de eigen waardengrammatica van de stylesheet, variabelen
inbegrepen:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## Stylesheets en thema's laden

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) leest één stylesheet;
[`read(*paths)`](../../reference/navkit/stylesheet.md#read) en
[`load(pairs)`](../../reference/navkit/stylesheet.md#load) voegen er meerdere op volgorde samen. Eerst worden de
variabelen van allemaal samengevoegd, waarbij latere winnen, dus een thema is een stylesheet met
variabeledefinities die na de regels wordt geladen.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

Een widget kan een eigen stylesheet meebrengen in
[`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet), die dan in plaats van die van de applicatie voor
hem en zijn deelboom geldt.

De regels van Navigator staan in `navigator/styles/navigator.nss` (met `attributes.nss`); elk thema in
`navigator/styles/themes/` definieert de variabelen. `load_scheme(theme)` in `navigator/lib/appearance/scheme.py`
importeert de widgets en leest ze op volgorde:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` kiest er een bij het starten en `--list-themes` noemt ze; de paletten van de gebruiker uit
*Opties > Kleuren* en opgeslagen thema's staan naast `navigator.ini`.
